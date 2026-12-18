## GigaDevice Semiconductor Inc.

## GD32F405xx Arm® Cortex®-M4 32-bit MCU

## Datasheet

Revision 2.9

(July 2026)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p2_pic1.png)

Logo

## Table of Contents

| Table of Contents                                                          |   1 |
|----------------------------------------------------------------------------|-----|
| List of Figures                                                            |   4 |
| List of Tables                                                             |   5 |
| 1. General description                                                     |   7 |
| 2. Device overview                                                         |   8 |
| 2.1. Device information                                                    |   8 |
| 2.2. Block diagram                                                         |  10 |
| 2.3. Pinouts and pin assignment                                            |  11 |
| 2.4. Memory map                                                            |  14 |
| 2.5. Clock tree                                                            |  17 |
| 2.6. Pin definitions                                                       |  18 |
| 2.6.1. GD32F405Xx LQFP144 pin definitions                                  |  18 |
| 2.6.2. GD32F405Vx LQFP100 pin definitions                                  |  26 |
| 2.6.3. GD32F405Vx BGA100 pin definitions                                   |  33 |
| 2.6.4. GD32F405Rx LQFP64 pin definitions                                   |  40 |
| 2.6.5. GD32F405xx pin alternate functions                                  |  46 |
| 3. Functional description                                                  |  53 |
| 3.1. Arm ® Cortex ® -M4 core                                               |  53 |
| 3.2. On-chip memory                                                        |  53 |
| 3.3. Clock, reset and supply management                                    |  54 |
| 3.4. Boot modes                                                            |  55 |
| 3.5. Power saving modes                                                    |  55 |
| 3.6. Analog to digital converter (ADC)                                     |  56 |
| 3.7. Digital to analog converter (DAC)                                     |  56 |
| 3.8. DMA                                                                   |  56 |
| 3.9. General-purpose inputs/outputs (GPIOs)                                |  57 |
| 3.10. Timers and PWM generation                                            |  57 |
| 3.11. Real time clock (RTC) and backup registers                           |  58 |
| 3.12. Inter-integrated circuit (I2C)                                       |  59 |
| 3.13. Serial peripheral interface (SPI)                                    |  59 |
| 3.14. Universal synchronous/asynchronous receiver transmitter (USART/UART) |  59 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p3_pic1.png)

Logo

| 3.15.   | Inter-IC sound (I2S) ...                                  |   60 |
|---------|-----------------------------------------------------------|------|
| 3.16.   | Universal serial bus full-speed interface (USBFS) ...     |   60 |
| 3.17.   | Universal serial bus high-speed interface (USBHS) ...     |   61 |
| 3.18.   | Controller area network (CAN) ...                         |   61 |
| 3.19.   | Secure digital input and output card interface (SDIO) ... |   61 |
| 3.20.   | Digital camera interface (DCI) ...                        |   61 |
| 3.21.   | Debug mode ...                                            |   62 |
| 3.22.   | Package and operation temperature ...                     |   62 |
| 4.      | Electrical characteristics ...                            |   63 |
| 4.1.    | Absolute maximum ratings ...                              |   63 |
| 4.2.    | Operating conditions characteristics ...                  |   63 |
| 4.3.    | Power consumption ...                                     |   65 |
| 4.4.    | EMC characteristics ...                                   |   73 |
| 4.5.    | Power supply supervisor characteristics ...               |   73 |
| 4.6.    | Electrical sensitivity ...                                |   75 |
| 4.7.    | External clock characteristics ...                        |   75 |
| 4.8.    | Internal clock characteristics ...                        |   78 |
| 4.9.    | PLL characteristics ...                                   |   79 |
| 4.10.   | Memory characteristics ...                                |   81 |
| 4.11.   | NRST pin characteristics ...                              |   81 |
| 4.12.   | GPIO characteristics ...                                  |   82 |
| 4.13.   | ADC characteristics ...                                   |   84 |
| 4.14.   | Temperature sensor characteristics ...                    |   86 |
| 4.15.   | DAC characteristics ...                                   |   86 |
| 4.16.   | I2C characteristics ...                                   |   87 |
| 4.17.   | SPI characteristics ...                                   |   89 |
| 4.18.   | I2S characteristics ...                                   |   91 |
| 4.19.   | USART characteristics ...                                 |   93 |
| 4.20.   | SDIO characteristics ...                                  |   93 |
| 4.21.   | CAN characteristics ...                                   |   93 |
| 4.22.   | USBFS characteristics ...                                 |   94 |
| 4.23.   | USBHS characteristics ...                                 |   95 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p4_pic1.png)

Logo

## GD32F405xx Datasheet

| 4.24.   | TIMER characteristics              |   95 |
|---------|------------------------------------|------|
| 4.25.   | DCI characteristics                |   96 |
| 4.26.   | WDGT characteristics               |   96 |
| 4.27.   | Parameter conditions               |   96 |
| 5.      | Package information                |   97 |
| 5.1.    | LQFP144 package outline dimensions |   97 |
| 5.2.    | BGA100 package outline dimensions  |   99 |
| 5.3.    | LQFP100 package outline dimensions |  101 |
| 5.4.    | LQFP64 package outline dimensions  |  103 |
| 5.5.    | Thermal characteristics            |  105 |
| 6.      | Ordering information               |  107 |
| 7.      | Revision history                   |  108 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p5_pic1.png)

Logo

## List of Figures

| Figure 2-1. GD32F405xx block diagram ...                                     |   10 |
|------------------------------------------------------------------------------|------|
| Figure 2-2. GD32F405Vx BGA100 pinouts ...                                    |   11 |
| Figure 2-3. GD32F405Zx LQFP144 pinouts ...                                   |   12 |
| Figure 2-4. GD32F405Vx LQFP100 pinouts ...                                   |   13 |
| Figure 2-5. GD32F405Rx LQFP64 pinouts ...                                    |   13 |
| Figure 2-6. GD32F405xx clock tree ...                                        |   17 |
| Figure 4-1. Recommended power supply decoupling capacitors(1) (2) ...        |   64 |
| Figure 4-2. Typical supply current consumption in Run mode ...               |   70 |
| Figure 4-3. Typical supply current consumption in Sleep mode ...             |   71 |
| Figure 4-4. Recommended PDR ON pin circuit ...                               |   75 |
| Figure 4-5. Recommended external NRST pin circuit(1) ...                     |   82 |
| Figure 4-6. I/O port AC characteristics definition ...                       |   83 |
| Figure 4-7. I2C bus timing diagram ...                                       |   88 |
| Figure 4-8. SPI timing diagram - master mode ...                             |   89 |
| Figure 4-9. SPI timing diagram - slave mode ...                              |   90 |
| Figure 4-10. I2S timing diagram - master mode ...                            |   92 |
| Figure 4-11. I2S timing diagram - slave mode ...                             |   92 |
| Figure 4-12. USBFS timings: definition of data signal rise and fall time ... |   94 |
| Figure 5-1. LQFP144 package outline ...                                      |   97 |
| Figure 5-2. LQFP144 recommended footprint ...                                |   98 |
| Figure 5-3. BGA100 package outline ...                                       |   99 |
| Figure 5-4. BGA100 recommended footprint ...                                 |  100 |
| Figure 5-5. LQFP100 package outline ...                                      |  101 |
| Figure 5-6. LQFP100 recommended footprint ...                                |  102 |
| Figure 5-7. LQFP64 package outline ...                                       |  103 |
| Figure 5-8. LQFP64 recommended footprint ...                                 |  104 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p6_pic1.png)

Logo

## List of Tables

| Table 2-1. GD32F405xx devices features and peripheral list...                                      |   8 |
|----------------------------------------------------------------------------------------------------|-----|
| Table 2-2. GD32F405xx memory map...                                                                |  14 |
| Table 2-3. GD32F405Zx LQFP144 pin definitions...                                                   |  18 |
| Table 2-4. GD32F405Vx LQFP100 pin definitions...                                                   |  26 |
| Table 2-5. GD32F405Vx BGA100 pin definitions ...                                                   |  33 |
| Table 2-6. GD32F405Rx LQFP64 pin definitions ...                                                   |  40 |
| Table 2-7. Port A alternate functions summary...                                                   |  46 |
| Table 2-8. Port B alternate functions summary...                                                   |  47 |
| Table 2-9. Port C alternate functions summary...                                                   |  48 |
| Table 2-10. Port D alternate functions summary ...                                                 |  49 |
| Table 2-11. Port E alternate functions summary ...                                                 |  50 |
| Table 2-12. Port F alternate functions summary ...                                                 |  51 |
| Table 2-13. Port G alternate functions summary ...                                                 |  51 |
| Table 2-14. Port H alternate functions summary ...                                                 |  52 |
| Table 4-1. Absolute maximum ratings(1)(4) ...                                                      |  63 |
| Table 4-2. DC operating conditions ...                                                             |  63 |
| Table 4-3. Clock frequency(1) ...                                                                  |  64 |
| Table 4-4. Operating conditions at Power up / Power down(1) ...                                    |  64 |
| Table 4-5. Start-up timings of Operating conditions(1)(2)(3) ...                                   |  64 |
| Table 4-6. Power saving mode wakeup timings characteristics(1) ...                                 |  65 |
| Table 4-7. Power consumption characteristics(2)(3)(4)(5)(6) ...                                    |  65 |
| Table 4-8. Peripheral current consumption characteristics(1) ...                                   |  71 |
| Table 4-9. EMS characteristics(1) ...                                                              |  73 |
| Table 4-10. EMI characteristics(1) ...                                                             |  73 |
| Table 4-11. Power supply supervisor characteristics...                                             |  73 |
| Table 4-12. ESD characteristics(1) ...                                                             |  75 |
| Table 4-13. Static latch-up characteristics(1) ...                                                 |  75 |
| Table 4-14. High speed external clock (HXTAL) generated from a crystal/ceramic characteristics. 75 |     |
| Table 4-15. High speed external clock characteristics (HXTAL in bypass mode) ...                   |  76 |
| Table 4-16. Low speed external clock (LXTAL) generated from a crystal/ceramic characteristics...   |  76 |
| Table 4-17. Low speed external user clock characteristics (LXTAL in bypass mode) ...               |  77 |
| Table 4-18. High speed internal clock (IRC16M) characteristics ...                                 |  78 |
| Table 4-19. High speed internal clock (IRC48M) characteristics ...                                 |  78 |
| Table 4-20. Low speed internal clock (IRC32K) characteristics ...                                  |  79 |
| Table 4-21. PLL characteristics...                                                                 |  79 |
| Table 4-22. PLL2S characteristics ...                                                              |  80 |
| Table 4-23. PLLSAI characteristics...                                                              |  80 |
| Table 4-24. PLL spread spectrum clock generation (SSCG) characteristics ...                        |  80 |
| Table 4-25. Flash memory characteristics(1) ...                                                    |  81 |
| Table 4-26. NRST pin characteristics ...                                                           |  81 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p7_pic1.png)

Logo

## GD32F405xx Datasheet

| Table 4-27. I/O port DC characteristics(1)(3) ...                  |   82 |
|--------------------------------------------------------------------|------|
| Table 4-28. I/O port AC characteristics(1)(2) ...                  |   83 |
| Table 4-29. ADC characteristics...                                 |   84 |
| Table 4-30. ADC RAIN max for fADC = 40 MHz(2) ...                  |   85 |
| Table 4-31. ADC dynamic accuracy at fADC = 30 MHz(1) ...           |   85 |
| Table 4-32. ADC dynamic accuracy at fADC = 30 MHz(1) ...           |   85 |
| Table 4-33. ADC dynamic accuracy at fADC = 36 MHz(1) ...           |   85 |
| Table 4-34. ADC dynamic accuracy at fADC = 40 MHz(1) ...           |   85 |
| Table 4-35. ADC static accuracy at fADC = 15 MHz(1) ...            |   86 |
| Table 4-36. Temperature sensor characteristics(1) ...              |   86 |
| Table 4-37. DAC characteristics...                                 |   86 |
| Table 4-38. I2C characteristics(1)(2) ...                          |   87 |
| Table 4-39. Standard SPI characteristics(1) ...                    |   89 |
| Table 4-40. I2S characteristics(1)(2) ...                          |   91 |
| Table 4-41. USART characteristics(1) ...                           |   93 |
| Table 4-42. SDIO characteristics(1)(2) ...                         |   93 |
| Table 4-43. USBFS start up time ...                                |   94 |
| Table 4-44. USBFS DC electrical characteristics ...                |   94 |
| Table 4-45. USBFS full speed-electrical characteristics(1) ...     |   94 |
| Table 4-46. TIMER characteristics(1) ...                           |   95 |
| Table 4-47. DCI characteristics(1) ...                             |   96 |
| Table 4-48. FWDGT min/max timeout period at 32 kHz (IRC32K)(1) ... |   96 |
| Table 4-49. WWDGT min-max timeout value at 42 MHz (fPCKL1)(1) ...  |   96 |
| Table 5-1. LQFP144 package dimensions ...                          |   97 |
| Table 5-2. BGA100 package dimensions ...                           |   99 |
| Table 5-3. LQFP100 package dimensions ...                          |  101 |
| Table 5-4. LQFP64 package dimensions ...                           |  103 |
| Table 5-5. Package thermal characteristics(1) ...                  |  105 |
| Table 6-1. Part ordering code for GD32F405xx devices ...           |  107 |
| Table 7-1. Revision history ...                                    |  108 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p8_pic1.png)

Logo

## 1. General description

The GD32F405xx device belongs to the connectivity line of GD32 MCU family. It is a new 32bit general-purpose microcontroller based on the Arm ® Cortex ® -M4 RISC core with best costperformance ratio in terms of enhanced processing capacity, reduced power consumption and peripheral set. The Cortex ® -M4 core features a Floating Point Unit (FPU) that accelerates single precision floating point math operations and supports all Arm ® single precision instructions and data types. It implements a full set of DSP instructions to address digital signal control markets that demand an efficient, easy-to-use blend of control and signal processing capabilities. It also provides a Memory Protection Unit (MPU) and powerful trace technology for enhanced application security and advanced debug support.

The GD32F405xx device incorporates the Arm ® Cortex ® -M4 32-bit processor core operating at 168 MHz frequency with Flash accesses zero wait states to obtain maximum efficiency. It provides up to 3072 KB on-chip Flash memory and 192 KB SRAM memory. An extensive range of enhanced I/Os and peripherals connected to two APB buses. The devices offer up to three 12-bit 2.6 MSPS ADCs, two 12-bit DACs, up to eight general 16-bit timers, two 16bit PWM advanced-control timers, two 32-bit general timers, and two 16-bit basic timers, as well as standard and advanced communication interfaces: up to three SPIs, three I2Cs, four USARTs and two UARTs, two I2Ss, two CANs, a SDIO, USBFS and USBHS. Additional peripherals as Digital camera interface (DCI) is included.

The device operates from a 2.6 to 3.6V power supply and available in -40 to +85 °C temperature range. Three power saving modes provide the flexibility for maximum optimization of power consumption, an especially important consideration in low power applications.

The above features make GD32F405xx devices suitable for a wide range of interconnection and advanced applications, especially in areas such as industrial control, consumer and handheld equipment, embedded modules, human machine interface, security and alarm systems, graphic display, automotive navigation, drone, IoT and so on.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p8_pic2.png)

Logo

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p9_pic1.png)

Logo

## 2. Device overview

## 2.1. Device information

Table 2-1. GD32F405xx devices features and peripheral list

| Part Number            | Part Number            | GD32F405xx - RE   | GD32F405xx - RG   | GD32F405xx - RK   | GD32F405xx - VG   | GD32F405xx - VK   | GD32F405xx - VG   | GD32F405xx - VK   | GD32F405xx - ZG   | GD32F405xx - ZK   | GD32F405xx   |
|------------------------|------------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|--------------|
| Flash                  | Code area (KB)         | 512               | 512               | 512               | 512               | 512               | 512               | 512               | 512               | 512               |              |
| Flash                  | Data area (KB)         | 0                 | 512               | 2560              | 512               | 2560              | 512               | 2560              | 512               | 2560              |              |
| Flash                  | Total (KB)             | 512               | 1024              | 3072              | 1024              | 3072              | 1024              | 3072              | 1024              | 3072              |              |
| SRAM (KB)              | SRAM (KB)              | 192               | 192               | 192               | 192               | 192               | 192               | 192               | 192               | 192               |              |
| General timer(16-bit)  | General timer(16-bit)  | 8                 | 8                 | 8                 | 8                 | 8                 | 8                 | 8                 | 8                 | 8                 |              |
| General timer(16-bit)  | General timer(16-bit)  | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        | (2-3,8-13)        |              |
| General timer (32-bit) | General timer (32-bit) | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |
| General timer (32-bit) | General timer (32-bit) | (1.4)             | (1.4)             | (1.4)             | (1.4)             | (1.4)             | (1.4)             | (1.4)             | (1.4)             | (1.4)             |              |
| Advanced timer(16-bit) | Advanced timer(16-bit) | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |
| Advanced timer(16-bit) | Advanced timer(16-bit) | (0.7)             | (0.7)             | (0.7)             | (0.7)             | (0.7)             | (0.7)             | (0.7)             | (0.7)             | (0.7)             |              |
| Basic timer(16-bit)    | Basic timer(16-bit)    | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |
| Basic timer(16-bit)    | Basic timer(16-bit)    | (5.6)             | (5.6)             | (5.6)             | (5.6)             | (5.6)             | (5.6)             | (5.6)             | (5.6)             | (5.6)             |              |
| SysTick                | SysTick                | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 |              |
| Watchdog               | Watchdog               | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |
| RTC                    | RTC                    | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 |              |
| USART                  | USART                  | 4                 | 4                 | 4                 | 4                 | 4                 | 4                 | 4                 | 4                 | 4                 |              |
| UART                   | UART                   | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |
| I2C                    | I2C                    | 3                 | 3                 | 3                 | 3                 | 3                 | 3                 | 3                 | 3                 | 3                 |              |
| SPI/I2S                | SPI/I2S                | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    | 3/2 (0-2)(1-2)    |                   |              |
| SDIO                   | SDIO                   | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 |              |
| CAN                    | CAN                    | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |
| USB                    | USB                    | FS+HS             | FS+HS             | FS+HS             | FS+HS             | FS+HS             | FS+HS             | FS+HS             | FS+HS             | FS+HS             |              |
| DCI                    | DCI                    | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 |              |
| GPIO                   | GPIO                   | 51                | 51                | 51                | 82                | 82                | 82                | 82                | 114               | 114               |              |
| ADC(CHs)               | ADC(CHs)               | 3(16)             | 3(16)             | 3(16)             | 3(16)             | 3(16)             | 3(16)             | 3(16)             | 3(24)             | 3(24)             |              |
| DAC                    | Units                  | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 | 1                 |              |
| DAC                    | Channels               | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 | 2                 |              |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p10_pic1.png)

Logo

| Part Number   | GD32F405xx - RE   | GD32F405xx - RG   | GD32F405xx - RK   | GD32F405xx - VG   | GD32F405xx - VK   | GD32F405xx - VG   | GD32F405xx - VK   | GD32F405xx - ZG   | ZK   |
|---------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|-------------------|------|
| Package       | LQFP64            | LQFP64            | LQFP100           | LQFP100           | BGA100            | BGA100            | LQFP144           | LQFP144           |      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p11_pic1.png)

Logo

## 2.2. Block diagram

Figure 2-1. GD32F405xx block diagram

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p11_pic2.png)

Electrical diagram

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p12_pic1.png)

Logo

## 2.3. Pinouts and pin assignment

Figure 2-2. GD32F405Vx BGA100 pinouts

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p12_pic2.png)

Flow chart

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p13_pic1.png)

Logo

## Figure 2-3. GD32F405Zx LQFP144 pinouts

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p13_pic2.png)

Flow chart

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p14_pic1.png)

Logo

## Figure 2-4. GD32F405Vx LQFP100 pinnouts

Figure 2-5. GD32F405Rx LQFP64 pinnouts

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p14_pic2.png)

Flow chart

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p14_pic3.png)

Flow chart

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p15_pic1.png)

Logo

## 2.4. Memory map

Table 2-2. GD32F405xx memory map

| Pre-defined Regions   | Bus   | Address                    | Peripherals   |
|-----------------------|-------|----------------------------|---------------|
| External Device       | AHB   | 0xC000 0000 - 0xDFFF FFFF  | Reserved      |
| External Device       | AHB   | 0xA000 1000 - 0xBFFF FFFF  | Reserved      |
| External Device       | AHB   | 0xA000 0000 - 0xA000 0FFF  | Reserved      |
| External RAM          | AHB2  | 0x9000 0000 - 0x9FFF FFFF  | Reserved      |
| External RAM          | AHB2  | 0x7000 0000 - 0x8FFF FFFF  | Reserved      |
| External RAM          | AHB2  | 0x6000 0000 - 0x6FFF FFFF  | Reserved      |
| External RAM          | AHB2  | 0x5006 0C00 - 0x5FFF FFFF  | Reserved      |
| External RAM          | AHB2  | 0x5006 0800 - 0x5006 0BFF  | TRNG          |
| External RAM          | AHB2  | 0x5005 0400 - 0x5006 07FFF | Reserved      |
| External RAM          | AHB2  | 0x5005 0000 - 0x5005 03FF  | DCI           |
| External RAM          | AHB2  | 0x5004 0000 - 0x5004 FFFF  | Reserved      |
| External RAM          | AHB2  | 0x5000 0000 - 0x5003 FFFF  | USBFS         |
| Peripheral            | AHB1  | 0x4008 0000 - 0x4FFF FFFF  | Reserved      |
| Peripheral            | AHB1  | 0x4004 0000 - 0x4007 FFFF  | USBHS         |
| Peripheral            | AHB1  | 0x4002 BC00 - 0x4003 FFFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 B000 - 0x4002 BBFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 A000 - 0x4002 AFFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 8000 - 0x4002 9FFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 6800 - 0x4002 7FFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 6400 - 0x4002 67FF  | DMA1          |
| Peripheral            | AHB1  | 0x4002 6000 - 0x4002 63FF  | DMA0          |
| Peripheral            | AHB1  | 0x4002 5000 - 0x4002 5FFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 4000 - 0x4002 4FFF  | BKP SRAM      |
| Peripheral            | AHB1  | 0x4002 3C00 - 0x4002 3FFF  | FMC           |
| Peripheral            | AHB1  | 0x4002 3800 - 0x4002 3BFF  | RCU           |
| Peripheral            | AHB1  | 0x4002 3400 - 0x4002 37FF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 3000 - 0x4002 33FF  | CRC           |
| Peripheral            | AHB1  | 0x4002 2400 - 0x4002 2FFF  | Reserved      |
| Peripheral            | AHB1  | 0x4002 2000 - 0x4002 23FF  | GPIOI         |
| Peripheral            | AHB1  | 0x4002 1C00 - 0x4002 1FFF  | GPIOH         |
| Peripheral            | AHB1  | 0x4002 1800 - 0x4002 1BFF  | GPIOG         |
| Peripheral            | AHB1  | 0x4002 1400 - 0x4002 17FF  | GPIOF         |
| Peripheral            | AHB1  | 0x4002 1000 - 0x4002 13FF  | GPIOE         |
| Peripheral            | AHB1  | 0x4002 0C00 - 0x4002 0FFF  | GPIOD         |
| Peripheral            | AHB1  | 0x4002 0800 - 0x4002 0BFF  | GPIOC         |
| Peripheral            | AHB1  | 0x4002 0400 - 0x4002 07FF  | GPIOB         |
| Peripheral            | AHB1  | 0x4002 0000 - 0x4002 03FF  | GPIOA         |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p16_pic1.png)

Logo

| Pre-defined Regions   | Bus   | Address                   | Peripherals   |
|-----------------------|-------|---------------------------|---------------|
|                       |       | 0x4001 6C00 - 0x4001 FFFF | Reserved      |
|                       |       | 0x4001 6800 - 0x4001 6BFF | Reserved      |
|                       |       | 0x4001 5800 - 0x4001 67FF | Reserved      |
|                       |       | 0x4001 5400 - 0x4001 57FF | Reserved      |
|                       |       | 0x4001 5000 - 0x4001 53FF | Reserved      |
|                       |       | 0x4001 4C00 - 0x4001 4FFF | Reserved      |
|                       |       | 0x4001 4800 - 0x4001 4BFF | TIMER10       |
|                       |       | 0x4001 4400 - 0x4001 47FF | TIMER9        |
|                       |       | 0x4001 4000 - 0x4001 43FF | TIMER8        |
|                       |       | 0x4001 3C00 - 0x4001 3FFF | EXTI          |
|                       | APB2  | 0x4001 3800 - 0x4001 3BFF | SYSCFG        |
|                       |       | 0x4001 3400 - 0x4001 37FF | Reserved      |
|                       |       | 0x4001 3000 - 0x4001 33FF | SPI0          |
|                       |       | 0x4001 2C00 - 0x4001 2FFF | SDIO          |
|                       |       | 0x4001 2400 - 0x4001 2BFF | Reserved      |
|                       |       | 0x4001 2300 - 0x4001 23FF | ADC0(1)       |
|                       |       | 0x4001 2200 - 0x4001 22FF | ADC2          |
|                       |       | 0x4001 2100 - 0x4001 21FF | ADC1          |
|                       |       | 0x4001 2000 - 0x4001 20FF | ADC0          |
|                       |       | 0x4001 1800 - 0x4001 1FFF | Reserved      |
|                       |       | 0x4001 1400 - 0x4001 17FF | USART5        |
|                       |       | 0x4001 1000 - 0x4001 13FF | USART0        |
|                       |       | 0x4001 0800 - 0x4001 0FFF | Reserved      |
|                       |       | 0x4001 0400 - 0x4001 07FF | TIMER7        |
|                       |       | 0x4001 0000 - 0x4001 03FF | TIMER0        |
|                       |       | 0x4001 C800 - 0x4001 FFFF | Reserved      |
|                       |       | 0x4001 C400 - 0x4001 C7FF | IREF          |
|                       |       | 0x4001 8000 - 0x4001 C3FF | Reserved      |
|                       |       | 0x4000 7C00 - 0x4000 7FFF | Reserved      |
|                       |       | 0x4000 7800 - 0x4000 7BFF | Reserved      |
|                       |       | 0x4000 7400 - 0x4000 77FF | DAC0          |
|                       |       | 0x4000 7000 - 0x4000 73FF | PMU           |
|                       |       | 0x4000 6C00 - 0x4000 6FFF | CTC           |
|                       |       | 0x4000 6800 - 0x4000 6BFF | CAN1          |
|                       |       | 0x4000 6400 - 0x4000 67FF | CAN0          |
|                       |       | 0x4000 6000 - 0x4000 63FF | Reserved      |
|                       |       | 0x4000 5C00 - 0x4000 5FFF | I2C2          |
|                       |       | 0x4000 5800 - 0x4000 5BFF | I2C1          |
|                       |       | 0x4000 5400 - 0x4000 57FF | I2C0          |
|                       |       | 0x4000 5000 - 0x4000 53FF | UART4         |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p17_pic1.png)

Logo

## GD32F405xx Datasheet

| Pre-defined Regions   | Bus   | Address                   | Peripherals                |
|-----------------------|-------|---------------------------|----------------------------|
|                       |       | 0x4000 4C00 - 0x4000 4FFF | UART3                      |
|                       |       | 0x4000 4800 - 0x4000 4BFF | USART2                     |
|                       |       | 0x4000 4400 - 0x4000 47FF | USART1                     |
|                       |       | 0x4000 4000 - 0x4000 43FF | I2S2_add                   |
|                       |       | 0x4000 3C00 - 0x4000 3FFF | SPI2/I2S2                  |
|                       |       | 0x4000 3800 - 0x4000 3BFF | SPI1/I2S1                  |
|                       |       | 0x4000 3400 - 0x4000 37FF | I2S1_add                   |
|                       |       | 0x4000 3000 - 0x4000 33FF | FWDGT                      |
|                       |       | 0x4000 2C00 - 0x4000 2FFF | WWDGT                      |
|                       |       | 0x4000 2800 - 0x4000 2BFF | RTC                        |
|                       |       | 0x4000 2400 - 0x4000 27FF | Reserved                   |
|                       |       | 0x4000 2000 - 0x4000 23FF | TIMER13                    |
|                       |       | 0x4000 1C00 - 0x4000 1FFF | TIMER12                    |
|                       |       | 0x4000 1800 - 0x4000 1BFF | TIMER11                    |
|                       |       | 0x4000 1400 - 0x4000 17FF | TIMER6                     |
|                       |       | 0x4000 1000 - 0x4000 13FF | TIMER5                     |
|                       |       | 0x4000 0C00 - 0x4000 0FFF | TIMER4                     |
|                       |       | 0x4000 0800 - 0x4000 0BFF | TIMER3                     |
|                       |       | 0x4000 0400 - 0x4000 07FF | TIMER2                     |
|                       |       | 0x4000 0000 - 0x4000 03FF | TIMER1                     |
| SRAM                  | AHB   | 0x20070000 - 0x3FFF FFFF  | Reserved                   |
| SRAM                  | AHB   | 0x2003000 - 0x2006 FFFF   | Reserved                   |
| SRAM                  | AHB   | 0x2002000 - 0x2002 FFFF   | Reserved                   |
| SRAM                  | AHB   | 0x2001 C000 - 0x2001 FFFF | SRAM1(16KB)                |
| SRAM                  | AHB   | 0x200000 - 0x2001 BFFF    | SRAM0(112KB)               |
| Code                  | AHB   | 0x1FFF C010 - 0x1FFF FFFF | Reserved                   |
| Code                  | AHB   | 0x1FFF C010 - 0x1FFF C00F | Option bytes(Bank 0)       |
| Code                  | AHB   | 0x1FFF 7A10 - 0x1FFF BFFF | Reserved                   |
| Code                  | AHB   | 0x1FFF 7800 - 0x1FFF 7A0F | OTP(512B)                  |
| Code                  | AHB   | 0x1FFF 0000 - 0x1FFF 77FF | Boot loader(30KB)          |
| Code                  | AHB   | 0x1FFF C010 - 0x1FFE FFFF | Reserved                   |
| Code                  | AHB   | 0x1FFF C000 - 0x1FFE C00F | Option bytes(Bank 1)       |
| Code                  | AHB   | 0x1001 0000 - 0x1FFE BFFF | Reserved                   |
| Code                  | AHB   | 0x1000 0000 - 0x1000 FFFF | TCMSRAM(64KB)              |
| Code                  | AHB   | 0x0830 0000 - 0x0FFF FFFF | Reserved                   |
| Code                  | AHB   | 0x0800 0000 - 0x082F FFFF | Main Flash(3072KB)         |
| Code                  | AHB   | 0x0000 0000 - 0x07FF FFFF | Aliased to the boot device |

## Note:

(1) ADC\_SSTAT, ADC\_SYNCCTL, ADC\_SYNCDATA based on base address of ADC0.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p18_pic1.png)

Logo

## 2.5. Clock tree

Figure 2-6. GD32F405xx clock tree

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p18_pic2.png)

Flow chart

## Legend:

HXTAL: High speed crystal oscillator LXTAL: Low speed crystal oscillator IRC16M: Internal 16M RC oscillators IRC32K: Internal 32K RC oscillator IRC48M: Internal 48M RC oscillators

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p19_pic1.png)

Logo

## 2.6. Pin definitions

## 2.6.1. GD32F405Zx LQFP144 pin definitions

Table 2-3. GD32F405Zx LQFP144 pin definitions

| GD32F405Zx LQFP144 - Pin Name   |   GD32F405Zx LQFP144 - Pins | GD32F405Zx LQFP144 - Pin Type(1)   | GD32F405Zx LQFP144 - I/O Level(2)   | GD32F405Zx LQFP144 - Functions description   |
|---------------------------------|-----------------------------|------------------------------------|-------------------------------------|----------------------------------------------|
| PE2                             |                           1 | I/O                                | 5VT                                 | Default: PE2                                 |
| PE2                             |                           1 | I/O                                | 5VT                                 | Alternate: EVENTOUT                          |
| PE3                             |                           2 | I/O                                | 5VT                                 | Default: PE3                                 |
| PE3                             |                           2 | I/O                                | 5VT                                 | Alternate: TRACED0, EVENTOUT                 |
| PE4                             |                           3 | I/O                                | 5VT                                 | Default: PE4                                 |
| PE4                             |                           3 | I/O                                | 5VT                                 | Alternate: DCI_D4, EVENTOUT                  |
| PE5                             |                           4 | I/O                                | 5VT                                 | Default: PE5                                 |
| PE5                             |                           4 | I/O                                | 5VT                                 | Alternate: TIMER8_CH0, DCI_D6, EVENTOUT      |
| PE6                             |                           5 | I/O                                | 5VT                                 | Default: PE6                                 |
| PE6                             |                           5 | I/O                                | 5VT                                 | Alternate: TIMER8_CH1, DCI_D7, EVENTOUT      |
| VBAT                            |                           6 | P                                  | -                                   | Default: VBAT                                |
| PC13-TAMPER-RTC                 |                           7 | I/O                                | 5VT                                 | Default: PC13                                |
| PC13-TAMPER-RTC                 |                           7 | I/O                                | 5VT                                 | Alternate: EVENTOUT                          |
| PC13-TAMPER-RTC                 |                           7 | I/O                                | 5VT                                 | Additional: RTC_TAMP0, RTC_OUT, RTC_TS       |
| PC14-OSC32IN                    |                           8 | I/O                                | 5VT                                 | Default: PC14                                |
| PC14-OSC32IN                    |                           8 | I/O                                | 5VT                                 | Alternate: EVENTOUT                          |
| PC14-OSC32IN                    |                           8 | I/O                                | 5VT                                 | Additional: OSC32IN                          |
| PC15-OSC32OU                    |                           9 | I/O                                | 5VT                                 | Default: PC15                                |
| PC15-OSC32OU                    |                           9 | I/O                                | 5VT                                 | Alternate: EVENTOUT                          |
| PC15-OSC32OU                    |                           9 | I/O                                | 5VT                                 | Additional: OSC32OUT                         |
| PF0                             |                          10 | I/O                                | 5VT                                 | Default: PF0                                 |
| PF0                             |                          10 | I/O                                | 5VT                                 | Alternate: I2C1_SDA, EVENTOUT, CTC_SYNC      |
| PF1                             |                          11 | I/O                                | 5VT                                 | Default: PF1                                 |
| PF1                             |                          11 | I/O                                | 5VT                                 | Alternate: I2C1_SCL, EVENTOUT                |
| PF2                             |                          12 | I/O                                | 5VT                                 | Default: PF2                                 |
| PF2                             |                          12 | I/O                                | 5VT                                 | Alternate: I2C1_SMBA, EVENTOUT               |
| PF3                             |                          13 | I/O                                | 5VT                                 | Default: PF3                                 |
| PF3                             |                          13 | I/O                                | 5VT                                 | Alternate: EVENTOUT, I2C1_TXFRAME            |
| PF3                             |                          13 | I/O                                | 5VT                                 | Additional: ADC2_IN9                         |
| PF4                             |                          14 | I/O                                | 5VT                                 | Default: PF4                                 |
| PF4                             |                          14 | I/O                                | 5VT                                 | Alternate: EVENTOUT                          |
| PF4                             |                          14 | I/O                                | 5VT                                 | Additional: ADC2_IN14                        |
| PF5                             |                          15 | I/O                                | 5VT                                 | Default: PF5                                 |
| PF5                             |                          15 | I/O                                | 5VT                                 | Alternate: EVENTOUT                          |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p20_pic1.png)

Logo

| Pin Name     |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                            |
|--------------|--------|---------------|----------------|--------------------------------------------------------------------------------------------------|
|              |        |               |                | Additional: ADC2_IN15                                                                            |
| VSS          |     16 | P             | -              | Default: VSS                                                                                     |
| VDD          |     17 | P             | -              | Default: VDD                                                                                     |
| PF6          |     18 | I/O           | 5VT            | Default: PF6 Alternate: TIMER9_CH0, EVENTOUT Additional: ADC2_IN4                                |
| PF7          |     19 | I/O           | 5VT            | Default: PF7 Alternate: TIMER10_CH0, EVENTOUT Additional: ADC2_IN5                               |
| PF8          |     20 | I/O           | 5VT            | Default: PF8 Alternate: TIMER12_CH0, EVENTOUT Additional: ADC2_IN6                               |
| PF9          |     21 | I/O           | 5VT            | Default: PF9 Alternate: TIMER13_CH0, EVENTOUT Additional: ADC2_IN7                               |
| PF10         |     22 | I/O           | 5VT            | Default: PF10 Alternate: DCI_D11, EVENTOUT Additional: ADC2_IN8                                  |
| PH0/OSCI N   |     23 | I/O           | 5VT            | Default: PH0, OSCIN Alternate: EVENTOUT Additional: OSCIN                                        |
| PH1/OSC O UT |     24 | I/O           | 5VT            | Default: PH1, OSCOUT Alternate: EVENTOUT Additional: OSCOUT                                      |
| NRST         |     25 | -             | -              | Default: NRST                                                                                    |
| PC0          |     26 | I/O           | 5VT            | Default: PC0 Alternate: USBHS_ULPI_STP, EVENTOUT Additional: ADC012_IN10                         |
| PC1          |     27 | I/O           | 5VT            | Default: PC1 Alternate: SPI2_MOSI, I2S2_SD, SPI1_MOSI, I2S1_SD, EVENTOUT Additional: ADC012_IN11 |
| PC2          |     28 | I/O           | 5VT            | Default: PC2 Alternate: SPI1_MISO, I2S1_ADD_SD,USBHS_ULPI_DIR, EVENTOUT Additional: ADC012_IN12  |
| PC3          |     29 | I/O           | 5VT            | Default: PC3 Alternate: SPI1_MOSI, I2S1_SD,USBHS_ULPI_NXT, EVENTOUT Additional: ADC012_IN13      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p21_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                                  |
|------------|--------|---------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| VDD        |     30 | P             | -              | Default: VDD                                                                                                                                           |
| VSSA       |     31 | P             | -              | Default: VSSA                                                                                                                                          |
| VREFP      |     32 | P             | -              | Default: VREFP                                                                                                                                         |
| VDDA       |     33 | P             | -              | Default: VDDA                                                                                                                                          |
| PA0-WKUP   |     34 | I/O           | 5VT            | Default: PA0 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER4_CH0, TIMER7_ETI, USART1_CTS, UART3_TX, EVENTOUT Additional: ADC012_IN0, WKUP                    |
| PA1        |     35 | I/O           | 5VT            | Default: PA1 Alternate: TIMER1_CH1, TIMER4_CH1, USART1_RTS, UART3_RX, EVENTOUT Additional: ADC012_IN1                                                  |
| PA2        |     36 | I/O           | 5VT            | Default: PA2 Alternate: TIMER1_CH2, TIMER4_CH2, TIMER8_CH0, I2S_CKIN, USART1_TX, EVENTOUT Additional: ADC012_IN2                                       |
| PA3        |     37 | I/O           | 5VT            | Default: PA3 Alternate: TIMER1_CH3, TIMER4_CH3, TIMER8_CH1, I2S1_MCK, USART1_RX,USBHS_ULPI_D0, EVENTOUT Additional: ADC012_IN3                         |
| VSS        |     38 | P             | -              | Default: VSS                                                                                                                                           |
| VDD        |     39 | P             | -              | Default: VDD                                                                                                                                           |
| PA4        |     40 | I/O           |                | Default: SPI0_NSS, SPI2_NSS, I2S2_WS, USART1_CK, USBHS_SOF, DCI_HSYNC, EVENTOUT Additional: ADC01_IN4, DAC0_OUT0                                       |
| PA5        |     41 | I/O           |                | Default: PA5 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER7_CH0_ON, SPI0_SCK, USBHS_ULPI_CK, EVENTOUT Additional: ADC01_IN5, DAC0_OUT1                      |
| PA6        |     42 | I/O           | 5VT            | Default: PA6 Alternate: TIMER0_BRKIN, TIMER2_CH0, TIMER7_BRKIN, SPI0_MISO, I2S1_MCK, TIMER12_CH0, SDIO_CMD, DCI_PIXCLK, EVENTOUT Additional: ADC01_IN6 |
| PA7        |     43 | I/O           | 5VT            | Default: PA7 Alternate: TIMER0_CH0_ON, TIMER2_CH1, TIMER7_CH0_ON, SPI0_MOSI,TIMER13_CH0, EVENTOUT Additional: ADC01_IN7                                |
| PC4        |     44 | I/O           | 5VT            | Default: PC4                                                                                                                                           |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p22_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                             |
|------------|--------|---------------|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | Alternate: EVENTOUT Additional: ADC01_IN14                                                                                                        |
| PC5        |     45 | I/O           | 5VT            | Default: PC5 Alternate: USART2_RX, EVENTOUT Additional: ADC01_IN15                                                                                |
| PB0        |     46 | I/O           | 5VT            | Default: PB0 Alternate: TIMER0_CH1_ON, TIMER2_CH2, TIMER7_CH1_ON, SPI2_MOSI, I2S2_SD,USBHS_ULPI_D1, SDIO_D1, EVENTOUT Additional: ADC01_IN8, IREF |
| PB1        |     47 | I/O           | 5VT            | Default: PB1 Alternate: TIMER0_CH2_ON, TIMER2_CH3, TIMER7_CH2_ON, USBHS_ULPI_D2, SDIO_D2, EVENTOUT Additional: ADC01_IN9                          |
| PB2        |     48 | I/O           | 5VT            | Default: PB2, BOOT1 Alternate: TIMER1_CH3, SPI2_MOSI, I2S2_SD, USBHS_ULPI_D4, SDIO_CK, EVENTOUT                                                   |
| PF11       |     49 | I/O           | 5VT            | Default: PF11 Alternate: DCI_D12, EVENTOUT                                                                                                        |
| PF12       |     50 | I/O           | 5VT            | Default: PF12 Alternate: EVENTOUT                                                                                                                 |
| VSS        |     51 | P             | -              | Default: VSS                                                                                                                                      |
| VDD        |     52 | P             | -              | Default: VDD                                                                                                                                      |
| PF13       |     53 | I/O           | 5VT            | Default: PF13 Alternate: EVENTOUT                                                                                                                 |
| PF14       |     54 | I/O           | 5VT            | Default: PF14 Alternate: EVENTOUT                                                                                                                 |
| PF15       |     55 | I/O           | 5VT            | Default: PF15 Alternate: EVENTOUT                                                                                                                 |
| PG0        |     56 | I/O           | 5VT            | Default: PG0 Alternate: EVENTOUT                                                                                                                  |
| PG1        |     57 | I/O           | 5VT            | Default: PG1 Alternate: EVENTOUT                                                                                                                  |
| PE7        |     58 | I/O           | 5VT            | Default: PE7 Alternate: TIMER0_ETI, EVENTOUT                                                                                                      |
| PE8        |     59 | I/O           | 5VT            | Default: PE8 Alternate: TIMER0_CH0_ON, EVENTOUT                                                                                                   |
| PE9        |     60 | I/O           | 5VT            | Default: PE9 Alternate: TIMER0_CH0, EVENTOUT                                                                                                      |
| VSS        |     61 | P             | -              | Default: VSS                                                                                                                                      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p23_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                        |
|------------|--------|---------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| VDD        |     62 | P             | -              | Default: VDD                                                                                                                                 |
| PE10       |     63 | I/O           | 5VT            | Default: PE10 Alternate: TIMER0_CH1_ON, EVENTOUT                                                                                             |
| PE11       |     64 | I/O           | 5VT            | Default: PE11 Alternate:TIMER0_CH1, EVENTOUT                                                                                                 |
| PE12       |     65 | I/O           | 5VT            | Default: PE12 Alternate:TIMER0_CH2_ON, EVENTOUT                                                                                              |
| PE13       |     66 | I/O           | 5VT            | Default: PE13 Alternate:TIMER0_CH2, EVENTOUT                                                                                                 |
| PE14       |     67 | I/O           | 5VT            | Default: PE14 Alternate:TIMER0_CH3, EVENTOUT                                                                                                 |
| PE15       |     68 | I/O           | 5VT            | Default: PE15 Alternate: TIMER0_BRKIN, EVENTOUT                                                                                              |
| PB10       |     69 | I/O           | 5VT            | Default: PB10 Alternate: TIMER1_CH2,I2C1_SCL, SPI1_SCK, I2S1_CK, I2S2_MCK, USART2_TX, USBHS_ULPI_D3, SDIO_D7, EVENTOUT                       |
| PB11       |     70 | I/O           | 5VT            | Default: PB11 Alternate: TIMER1_CH3, I2C1_SDA, I2S_CKIN, USART2_RX, USBHS_ULPI_D4, EVENTOUT                                                  |
| NC         |     71 | -             | -              | -                                                                                                                                            |
| VDD        |     72 | P             | -              | Default: VDD                                                                                                                                 |
| PB12       |     73 | I/O           | 5VT            | Default: PB12 Alternate: TIMER0_BRKIN, I2C1_SMBA, SPI1_NSS, I2S1_WS, USART2_CK, CAN1_RX, USBHS_ULPI_D5, USBHS_ID, EVENTOUT                   |
| PB13       |     74 | I/O           | 5VT            | Default: PB13 Alternate: TIMER0_CH0_ON, SPI1_SCK, I2S1_CK, USART2_CTS, CAN1_TX, USBHS_ULPI_D6, EVENTOUT, I2C1_TXFRAME Additional: USBHS_VBUS |
| PB14       |     75 | I/O           | 5VT            | Default: PB14 Alternate: TIMER0_CH1_ON, TIMER7_CH1_ON, SPI1_MISO, I2S1_ADD_SD, USART2_RTS, TIMER11_CH0, USBHS_DM, EVENTOUT                   |
| PB15       |     76 | I/O           | 5VT            | Default: PB15 Alternate: RTC_REFIN, TIMER0_CH2_ON, TIMER7_CH2_ON, SPI1_MOSI, I2S1_SD, TIMER11_CH1, USBHS_DP, EVENTOUT                        |
| PD8        |     77 | I/O           | 5VT            | Default: PD8                                                                                                                                 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p24_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)                   | Functions description                                                                                |
|------------|--------|---------------|--------------------------------|------------------------------------------------------------------------------------------------------|
|            |        |               | Alternate: USART2_TX, EVENTOUT |                                                                                                      |
| PD9        |     78 | I/O           | 5VT                            | Default: PD9                                                                                         |
| PD9        |     78 | I/O           | 5VT                            | Alternate: USART2_RX, EVENTOUT                                                                       |
| PD10       |     79 | I/O           | 5VT                            | Default: PD10                                                                                        |
| PD10       |     79 | I/O           | 5VT                            | Alternate: USART2_CK, EVENTOUT                                                                       |
| PD11       |     80 | I/O           | 5VT                            | Default: PD11                                                                                        |
| PD11       |     80 | I/O           | 5VT                            | Alternate: USART2_CTS, EVENTOUT                                                                      |
| PD12       |     81 | I/O           | 5VT                            | Default: PD12                                                                                        |
| PD12       |     81 | I/O           | 5VT                            | Alternate: TIMER3_CH0,USART2_RTS, EVENTOUT                                                           |
| PD13       |     82 | I/O           | 5VT                            | Default: PD13                                                                                        |
| PD13       |     82 | I/O           | 5VT                            | Alternate: TIMER3_CH1, EVENTOUT                                                                      |
| VSS        |     83 | P             | -                              | Default: VSS                                                                                         |
| VSS        |     83 | P             | -                              | Default: VDD                                                                                         |
| VDD        |     84 | P             | -                              | Default: VDD                                                                                         |
| PD14       |     85 | I/O           | 5VT                            | Default: PD14                                                                                        |
| PD14       |     85 | I/O           | 5VT                            | Alternate: TIMER3_CH2, EVENTOUT                                                                      |
| PD15       |     86 | I/O           | 5VT                            | Default: PD15                                                                                        |
| PD15       |     86 | I/O           | 5VT                            | Alternate: TIMER3_CH3, EVENTOUT, CTC_SYNC                                                            |
| PG2        |     87 | I/O           | 5VT                            | Default: PG2                                                                                         |
| PG2        |     87 | I/O           | 5VT                            | Alternate: EVENTOUT                                                                                  |
| PG3        |     88 | I/O           | 5VT                            | Default: PG3                                                                                         |
| PG3        |     88 | I/O           | 5VT                            | Alternate: EVENTOUT                                                                                  |
| PG4        |     89 | I/O           | 5VT                            | Default: PG4                                                                                         |
| PG4        |     89 | I/O           | 5VT                            | Alternate: EVENTOUT                                                                                  |
| PG5        |     90 | I/O           | 5VT                            | Default: PG5                                                                                         |
| PG5        |     90 | I/O           | 5VT                            | Alternate: EVENTOUT                                                                                  |
| PG6        |     91 | I/O           | 5VT                            | Default: PG6                                                                                         |
| PG6        |     91 | I/O           | 5VT                            | Alternate: DCI_D12, EVENTOUT                                                                         |
| PG7        |     92 | I/O           | 5VT                            | Default: PG7                                                                                         |
| PG7        |     92 | I/O           | 5VT                            | Alternate: USART5_CK, DCI_D13, EVENTOUT                                                              |
| PG8        |     93 | I/O           | 5VT                            | Default: PG8                                                                                         |
| PG8        |     93 | I/O           | 5VT                            | Alternate: USART5_RTS, EVENTOUT                                                                      |
| VSS        |     94 | P             | -                              | Default: VSS                                                                                         |
| VSS        |     94 | P             | -                              | Default: VDD                                                                                         |
| VDD        |     95 | P             | -                              | Default: PC6                                                                                         |
| PC6        |     96 | I/O           | 5VT                            | Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                    |
| PC7        |     97 | I/O           | 5VT                            | Default: PC7                                                                                         |
| PC7        |     97 | I/O           | 5VT                            | Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT |
| PC8        |     98 | I/O           | 5VT                            | Default: PC8                                                                                         |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p25_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                       |
|------------|--------|---------------|----------------|-----------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                                     |
| PC9        |     99 | I/O           | 5VT            | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CKIN, SDIO_D1, DCI_D3, EVENTOUT                      |
| PA8        |    100 | I/O           | 5VT            | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                    |
| PA9        |    101 | I/O           | 5VT            | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMRA, I1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS |
| PA10       |    102 | I/O           | 5VT            | Default: PA10 Alternate: TIMER0_CH2, I2C2_TXFRAME, USART0_RX, USBFS_ID, DCI_D1, EVENTOUT                                    |
| PA11       |    103 | I/O           | 5VT            | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CANO_RX, USBFS_DM, EVENTOUT                                     |
| PA12       |    104 | I/O           | 5VT            | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CANO_TX, USBFS_DP, EVENTOUT                                     |
| PA13       |    105 | I/O           | 5VT            | Default: JTMS, SWDIO, PA13 Alternate: EVENTOUT                                                                              |
| NC         |    106 | -             | -              | -                                                                                                                           |
| VSS        |    107 | P             | -              | Default: VSS                                                                                                                |
| VDD        |    108 | P             | -              | Default: VDD                                                                                                                |
| PA14       |    109 | I/O           | 5VT            | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                              |
| PA15       |    110 | I/O           | 5VT            | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI0_NSS, SPI2_NSS, I2S2_WS, USART0_TX, EVENTOUT                     |
| PC10       |    111 | I/O           | 5VT            | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                  |
| PC11       |    112 | I/O           | 5VT            | Default: PC11 Alternate: I2S2_ADD_SD, SPI2_MISO, USART2_RX, UART3_RX, SDIO_D3, DCI_D4, EVENTOUT                             |
| PC12       |    113 | I/O           | 5VT            | Default: PC12 Alternate: I2C1_SDA, SPI2_MOSI, I2S2_SD, USART2_CK, UART4_TX, SDIO_CK, DCI_D9, EVENTOUT                       |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p26_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                          |
|------------|--------|---------------|----------------|----------------------------------------------------------------------------------------------------------------|
| PD0        |    114 | I/O           | 5VT            | Default: PD0 Alternate: SPI2_MOSI, I2S2_SD, CAN0_RX, EVENTOUT                                                  |
| PD1        |    115 | I/O           | 5VT            | Default: PD1 Alternate: SPI1_NSS, I2S1_WS, CAN0_TX, EVENTOUT                                                   |
| PD2        |    116 | I/O           | 5VT            | Default: PD2 Alternate: TIMER2_ETI, UART4_RX, SDIO_CMD, DCI_D11, EVENTOUT                                      |
| PD3        |    117 | I/O           | 5VT            | Default: PD3 Alternate: SPI1_SCK, I2S1_CK, USART1_CTS, DCI_D5, EVENTOUT                                        |
| PD4        |    118 | I/O           | 5VT            | Default: PD4 Alternate: USART1_RTS, EVENTOUT                                                                   |
| PD5        |    119 | I/O           | 5VT            | Default: PD5 Alternate: USART1_TX, EVENTOUT                                                                    |
| VSS        |    120 | P             | -              | Default: VSS                                                                                                   |
| VDD        |    121 | P             | -              | Default: VDD                                                                                                   |
| PD6        |    122 | I/O           | 5VT            | Default: PD6 Alternate: SPI2_MOSI, I2S2_SD, USART1_RX, DCI_D10, EVENTOUT                                       |
| PD7        |    123 | I/O           | 5VT            | Default: PD7 Alternate: USART1_CK, EVENTOUT                                                                    |
| PG9        |    124 | I/O           | 5VT            | Default: PG9 Alternate: USART5_RX, DCI_VSYNC, EVENTOUT                                                         |
| PG10       |    125 | I/O           | 5VT            | Default: PG10 Alternate: DCI_D2, EVENTOUT                                                                      |
| PG11       |    126 | I/O           | 5VT            | Default: PG11 Alternate: DCI_D3, EVENTOUT                                                                      |
| PG12       |    127 | I/O           | 5VT            | Default: PG12 Alternate: USART5_RTS, EVENTOUT                                                                  |
| PG13       |    128 | I/O           | 5VT            | Default: PG13 Alternate: USART5_CTS, EVENTOUT                                                                  |
| PG14       |    129 | I/O           | 5VT            | Default: PG14 Alternate: USART5_TX, EVENTOUT                                                                   |
| VSS        |    130 | P             | -              | Default: VSS                                                                                                   |
| VDD        |    131 | P             | -              | Default: VDD                                                                                                   |
| PG15       |    132 | I/O           | 5VT            | Default: PG15 Alternate: USART5_CTS, DCI_D13, EVENTOUT                                                         |
| PB3        |    133 | I/O           | 5VT            | Default: JTDO, PB3 Alternate: TRACESWO, TIMER1_CH1, SPI0_SCK, SPI2_SCK, I2S2_CK, USART0_RX, I2C1_SDA, EVENTOUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p27_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                     |
|------------|--------|---------------|----------------|---------------------------------------------------------------------------------------------------------------------------|
| PB4        |    134 | I/O           | 5VT            | Default: TIMER2_CH0, I2C0_TXFRAME, SPI0_MISO, SPI2_MISO, I2S2_ADD_SD, I2C2_SDA, SDIO_D0, EVENTOUT                         |
| PB5        |    135 | I/O           | 5VT            | Default: PB5 Altern: TIMER2_CH1, I2C0_SMBA, SPI0_MOSI, SPI2_MOSI, I2S2_SD, CAN1_RX, USBHS_ULPI_D7, DCI_D10, EVENTOUT      |
| PB6        |    136 | I/O           | 5VT            | Default: PB6 Altern: TIMER3_CH0, I2C0_SCI, USART0_TX, CAN1_TX, DCI_D5, EVENTOUT                                           |
| PB7        |    137 | I/O           | 5VT            | Default: PB7 Altern: TIMER3_CH1, I2C0_SDA, USART0_RX, DCI_VSYNC, EVENTOUT                                                 |
| BOOT0      |    138 | I/O           | 5VT            | Default: BOOT0                                                                                                            |
| PB8        |    139 | I/O           | 5VT            | Default: PB8 Altern: TIMER1_CH0, TIMER1_ETI, TIMER3_CH2, TIMER9_CH0, I2C0_SCL, CAN0_RX, SDIO_D4, DCI_D6, EVENTOUT         |
| PB9        |    140 | I/O           | 5VT            | Default: PB9 Altern: TIMER1_CH1, TIMER3_CH3, TIMER10_CH0, I2C0_SDA, SPI1_NSS, I2S1_WS, CAN0_TX, SDIO_D5, DCI_D7, EVENTOUT |
| PE0        |    141 | I/O           | 5VT            | Default: PE0 Altern: TIMER3_ETI, DCI_D2, EVENTOUT                                                                         |
| PE1        |    142 | I/O           | 5VT            | Default: PE1 Altern: TIMER0_CH1_ON, DCI_D3, EVENTOUT                                                                      |
| PDR_ON     |    143 | P             | -              | Default: PDR_ON                                                                                                           |
| VDD        |    144 | P             | -              | Default: VDD                                                                                                              |

## Notes:

- (1) Type: I = input, O = output, P = power.
- (2) I/O Level: 5VT = 5 V tolerant.

## 2.6.2. GD32F405Vx LQFP100 pin definitions

Table 2-4. GD32F405Vx LQFP100 pin definitions

| GD32F405Vx LQFP100 - Pin Name   |   GD32F405Vx LQFP100 - Pins | GD32F405Vx LQFP100 - Pin Type(1)   | GD32F405Vx LQFP100 - I/O Level(2)   | GD32F405Vx LQFP100 - Functions description   |
|---------------------------------|-----------------------------|------------------------------------|-------------------------------------|----------------------------------------------|
| PE2                             |                           1 | I/O                                | 5VT                                 | Default: PE2                                 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p28_pic1.png)

Logo

| GD32F405Vx LQFP100 - Pin Name   |   GD32F405Vx LQFP100 - Pins | GD32F405Vx LQFP100 - Pin Type(1)   | GD32F405Vx LQFP100 - I/O Level(2)   | GD32F405Vx LQFP100 - Functions description                                                       | GD32F405Vx LQFP100 - Functions description   |
|---------------------------------|-----------------------------|------------------------------------|-------------------------------------|--------------------------------------------------------------------------------------------------|----------------------------------------------|
|                                 |                             |                                    |                                     | Alternate: EVENTOUT                                                                              |                                              |
| PE3                             |                           2 | I/O                                | 5VT                                 | Default: PE3 Alternate: EVENTOUT                                                                 |                                              |
| PE4                             |                           3 | I/O                                | 5VT                                 | Default: PE4 Alternate: DCI_D4, EVENTOUT                                                         |                                              |
| PE5                             |                           4 | I/O                                | 5VT                                 | Default: PE5 Alternate:TIMER8_CH0, DCI_D6, EVENTOUT                                              |                                              |
| PE6                             |                           5 | I/O                                | 5VT                                 | Default: PE6 Alternate: TIMER8_CH1, DCI_D7, EVENTOUT                                             |                                              |
| VBAT                            |                           6 | P                                  | -                                   | Default: VBAT                                                                                    |                                              |
| PC13-TAMPER-RTC                 |                           7 | I/O                                | 5VT                                 | Default: PC13 Alternate: EVENTOUT Additional: RTC_TAMP0, RTC_OUT, RTC_TS                         |                                              |
| PC14-OSC32IN                    |                           8 | I/O                                | 5VT                                 | Default: PC14 Alternate: EVENTOUT Additional: OSC32IN                                            |                                              |
| PC15-OSC32OT UT                 |                           9 | I/O                                | 5VT                                 | Default: PC15 Alternate: EVENTOUT Additional: OSC32OUT                                           |                                              |
| VSS                             |                          10 | P                                  | -                                   | Default: VSS                                                                                     |                                              |
| VDD                             |                          11 | P                                  | -                                   | Default: VDD                                                                                     |                                              |
| PH0/OSCIN                       |                          12 | I/O                                | 5VT                                 | Default: PH0, OSCIN Alternate: EVENTOUT Additional: OSCIN                                        |                                              |
| PH1/OSCOUT                      |                          13 | I/O                                | 5VT                                 | Default: PH1, OSCOUT Alternate: EVENTOUT Additional: OSCOUT                                      |                                              |
| NRST                            |                          14 | -                                  | -                                   | Default: NRST                                                                                    |                                              |
| PC0                             |                          15 | I/O                                | 5VT                                 | Default: PC0 Alternate: USBHS_ULPI_STP, EVENTOUT Additional: ADC012_IN10                         |                                              |
| PC1                             |                          16 | I/O                                | 5VT                                 | Default: PC1 Alternate: SPI2_MOSI, I2S2_SD, SPI1_MOSI, I2S1_SD, EVENTOUT Additional: ADC012_IN11 |                                              |
| PC2                             |                          17 | I/O                                | 5VT                                 | Default: PC2 Alternate: SPI1_MISO, I2S1_ADD_SD, USBHS_ULPI_DIR, EVENTOUT Additional: ADC012_IN12 |                                              |
| PC3                             |                          18 | I/O                                | 5VT                                 | Default: PC3                                                                                     |                                              |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p29_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                                  |
|------------|--------|---------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | Alternate: SPI1_MOSI, I2S1_SD, USBHS_ULPI_NXT, EVENTOUT                                                                                                |
| VDD        |     19 | P             | -              | Default: VDD                                                                                                                                           |
| VSSA       |     20 | P             | -              | Default: VSSA                                                                                                                                          |
| VREF       |     21 | P             | -              | Default: VREF                                                                                                                                          |
| VDDA       |     22 | P             | -              | Default: VDDA                                                                                                                                          |
| PA0-WKUP   |     23 | I/O           | 5VT            | Default: PA0 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER4_CH0, TIMER7_ETI, USART1_CTS, UART3_TX, EVENTOUT Additional: ADC012_IN0, WKUP                    |
| PA1        |     24 | I/O           | 5VT            | Default: PA1 Alternate: TIMER1_CH1, TIMER4_CH1, USART1_RTS, UART3_RX, EVENTOUT Additional: ADC012_IN1                                                  |
| PA2        |     25 | I/O           | 5VT            | Default: PA2 Alternate: TIMER1_CH2, TIMER4_CH2, TIMER8_CH0, I2S_CKIN, USART1_TX, EVENTOUT Additional: ADC012_IN2                                       |
| PA3        |     26 | I/O           | 5VT            | Default: PA3 Alternate: TIMER1_CH3, TIMER4_CH3, TIMER8_CH1, I2S1_MCK, USART1_RX, USBHS_ULPI_D0, EVENTOUT Additional: ADC012_IN3                        |
| VSS        |     27 | P             | -              | Default: VSS                                                                                                                                           |
| VDD        |     28 | P             | -              | Default: VDD                                                                                                                                           |
| PA4        |     29 | I/O           |                | Default: PA4 Alternate: SPI0_NSS, SPI2_NSS, I2S2_WS, USART1_CK, USBHS_SOF, DC1_HSYNC, EVENTOUT Additional: ADC01_IN4, DAC0_OUT0                        |
| PA5        |     30 | I/O           |                | Default: PA5 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER7_CH0_ON, SPI0_SCK, USBHS_ULPI_CK, EVENTOUT Additional: ADC01_IN5, DAC0_OUT1                      |
| PA6        |     31 | I/O           | 5VT            | Default: PA6 Alternate: TIMER0_BRKIN, TIMER2_CH0, TIMER7_BRKIN, SPI0_MISO, I2S1_MCK, TIMER12_CH0, SDIO_CMD, DCI_PIXCLK, EVENTOUT Additional: ADC01_IN6 |
| PA7        |     32 | I/O           | 5VT            | Default: PA7 Alternate: TIMER0_CH0_ON, TIMER2_CH1, TIMER7_CH0_ON,                                                                                      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p30_pic1.png)

Logo

| GD32F405xLQFP100 - Pin Name   |   GD32F405xLQFP100 - Pins | GD32F405xLQFP100 - Pin Type(1)   | GD32F405xLQFP100 - I/O Level(2)   | GD32F405xLQFP100 - Functions description                                                                                                            | GD32F405xLQFP100 - Functions description   |
|-------------------------------|---------------------------|----------------------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
|                               |                           |                                  |                                   | SPI10_MOSI, TIMER13_CH0, EVENTOUT Additional: ADC01_IN7                                                                                             |                                            |
| PC4                           |                        33 | I/O                              | 5VT                               | Default: PC4 Alternate: EVENTOUT Additional: ADC01_IN14                                                                                             |                                            |
| PC5                           |                        34 | I/O                              | 5VT                               | Default: PC5 Alternate: USART2_RX, EVENTOUT Additional: ADC01_IN15                                                                                  |                                            |
| PB0                           |                        35 | I/O                              | 5VT                               | Default: PB0 Alternate: TIMER0_CH1_ON, TIMER2_CH2, TIMER7_CH1_ON, SPI12_MOSI, I2S2_SD, USBHS_ULPI_D1, SDIO_D1, EVENTOUT Additional: ADC01_IN8, IREF |                                            |
| PB1                           |                        36 | I/O                              | 5VT                               | Default: PB1 Alternate: TIMER0_CH2_ON, TIMER2_CH3, TIMER7_CH2_ON, USBHS_ULPI_D2, SDIO_D2, EVENTOUT Additional: ADC01_IN9                            |                                            |
| PB2                           |                        37 | I/O                              | 5VT                               | Default: PB2, BOOT1 Alternate: TIMER1_CH3, SPI2_MOSI, I2S2_SD, USBHS_ULPI_D4, SDIO_CK, EVENTOUT                                                     |                                            |
| PE7                           |                        38 | I/O                              | 5VT                               | Default: PE7 Alternate: TIMER0_ETI, EVENTOUT                                                                                                        |                                            |
| PE8                           |                        39 | I/O                              | 5VT                               | Default: PE8 Alternate: TIMER0_CH0_ON, EVENTOUT                                                                                                     |                                            |
| PE9                           |                        40 | I/O                              | 5VT                               | Default: PE9 Alternate: TIMER0_CH0, EVENTOUT                                                                                                        |                                            |
| PE10                          |                        41 | I/O                              | 5VT                               | Default: PE10 Alternate: TIMER0_CH1_ON, EVENTOUT                                                                                                    |                                            |
| PE11                          |                        42 | I/O                              | 5VT                               | Default: PE11 Alternate: TIMER0_CH1, EVENTOUT                                                                                                       |                                            |
| PE12                          |                        43 | I/O                              | 5VT                               | Default: PE12 Alternate: TIMER0_CH2_ON, EVENTOUT                                                                                                    |                                            |
| PE13                          |                        44 | I/O                              | 5VT                               | Default: PE13 Alternate: TIMER0_CH2, EVENTOUT                                                                                                       |                                            |
| PE14                          |                        45 | I/O                              | 5VT                               | Default: PE14 Alternate: TIMER0_CH3, EVENTOUT                                                                                                       |                                            |
| PE15                          |                        46 | I/O                              | 5VT                               | Default: PE15 Alternate: TIMER0_BRKIN, EVENTOUT                                                                                                     |                                            |
| PB10                          |                        47 | I/O                              | 5VT                               | Default: PB10 Alternate: TIMER1_CH2, I2C1_SCL, SPI1_SCK, I2S1_CK,                                                                                   |                                            |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p31_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                        |
|------------|--------|---------------|----------------|----------------------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | I2S2_MCK, USART2_TX, USBHS_ULPI_D3, SDIO_D7, EVENTOUT                                                                                        |
| PB11       |     48 | I/O           | 5VT            | Default: PB11 Alternate: TIMER1_CH3, I2C1_SDA, I2S_CKIN, USART2_RX, USBHS_ULPI_D4, EVENTOUT                                                  |
| NC         |     49 | -             | -              | -                                                                                                                                            |
| VDD        |     50 | P             | -              | Default: VDD                                                                                                                                 |
| PB12       |     51 | I/O           | 5VT            | Default: PB12 Alternate: TIMER0_BRKIN, I2C1_SMBA, SPI1_NSS, I2S1_WS, USART2_CK, CAN1_RX, USBHS_ULPI_D5, USBHS_ID, EVENTOUT                   |
| PB13       |     52 | I/O           | 5VT            | Default: PB13 Alternate: TIMER0_CH0_ON, SPI1_SCK, I2S1_CK, USART2_CTS, CAN1_TX, USBHS_ULPI_D6, EVENTOUT, I2C1_TXFRAME Additional: USBHS_VBUS |
| PB14       |     53 | I/O           | 5VT            | Default: PB14 Alternate: TIMER0_CH1_ON, TIMER7_CH1_ON, SPI1_MISO, I2S1_ADD_SD, USART2_RTS, TIMER11_CH0, USBHS_DM, EVENTOUT                   |
| PB15       |     54 | I/O           | 5VT            | Default: PB15 Alternate: RTC_REFIN, TIMER0_CH2_ON, TIMER7_CH2_ON, SPI1_MOSI, I2S1_SD, TIMER11_CH1, USBHS_DP, EVENTOUT                        |
| PD8        |     55 | I/O           | 5VT            | Default: PD8 Alternate: USART2_TX, EVENTOUT                                                                                                  |
| PD9        |     56 | I/O           | 5VT            | Default: PD9 Alternate: USART2_RX, EVENTOUT                                                                                                  |
| PD10       |     57 | I/O           | 5VT            | Default: PD10 Alternate: USART2_CK, EVENTOUT                                                                                                 |
| PD11       |     58 | I/O           | 5VT            | Default: PD11 Alternate: USART2_CTS, EVENTOUT                                                                                                |
| PD12       |     59 | I/O           | 5VT            | Default: PD12 Alternate: TIMER3_CH0, USART2_RTS, EVENTOUT                                                                                    |
| PD13       |     60 | I/O           | 5VT            | Default: PD13 Alternate: TIMER3_CH1, EVENTOUT                                                                                                |
| PD14       |     61 | I/O           | 5VT            | Default: PD14 Alternate: TIMER3_CH2, EVENTOUT                                                                                                |
| PD15       |     62 | I/O           | 5VT            | Default: PD15 Alternate:TIMER3_CH3, EVENTOUT, CTC_SYNC                                                                                       |
| PC6        |     63 | I/O           | 5VT            | Default: PC6                                                                                                                                 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p32_pic1.png)

Logo

| GD32F405xv LQFP100 - Pin Name   |   GD32F405xv LQFP100 - Pins | GD32F405xv LQFP100 - Pin Type(1)   | GD32F405xv LQFP100 - I/O Level(2)   | GD32F405xv LQFP100 - Functions description                                                                                    | GD32F405xv LQFP100 - Functions description                                                                                    | GD32F405xv LQFP100 - Functions description                                                                                    | GD32F405xv LQFP100 - Functions description                                                                                    |
|---------------------------------|-----------------------------|------------------------------------|-------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------|
|                                 |                             |                                    |                                     | Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                                             | Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                                             | Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                                             | Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                                             |
| PC7                             |                          64 | I/O                                | 5VT                                 | Default: PC7 Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT             | Default: PC7 Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT             | Default: PC7 Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT             | Default: PC7 Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT             |
| PC8                             |                          65 | I/O                                | 5VT                                 | Default: PC8 Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                          | Default: PC8 Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                          | Default: PC8 Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                          | Default: PC8 Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                          |
| PC9                             |                          66 | I/O                                | 5VT                                 | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CHIN, SDIO_D1, DCI_D3, EVENTOUT                        | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CHIN, SDIO_D1, DCI_D3, EVENTOUT                        | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CHIN, SDIO_D1, DCI_D3, EVENTOUT                        | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CHIN, SDIO_D1, DCI_D3, EVENTOUT                        |
| PA8                             |                          67 | I/O                                | 5VT                                 | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                      | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                      | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                      | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                      |
| PA9                             |                          68 | I/O                                | 5VT                                 | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMBA, SPI1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMBA, SPI1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMBA, SPI1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMBA, SPI1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS |
| PA10                            |                          69 | I/O                                | 5VT                                 | Default: PA10 Alternate: TIMER0_CH2, USART0_RX, USBFS_ID, DCI_D1, EVENTOUT, I2C2_TXFRAME                                      | Default: PA10 Alternate: TIMER0_CH2, USART0_RX, USBFS_ID, DCI_D1, EVENTOUT, I2C2_TXFRAME                                      | Default: PA10 Alternate: TIMER0_CH2, USART0_RX, USBFS_ID, DCI_D1, EVENTOUT, I2C2_TXFRAME                                      | Default: PA10 Alternate: TIMER0_CH2, USART0_RX, USBFS_ID, DCI_D1, EVENTOUT, I2C2_TXFRAME                                      |
| PA11                            |                          70 | I/O                                | 5VT                                 | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CAN0_RX, USBFS_DM, EVENTOUT                                       | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CAN0_RX, USBFS_DM, EVENTOUT                                       | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CAN0_RX, USBFS_DM, EVENTOUT                                       | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CAN0_RX, USBFS_DM, EVENTOUT                                       |
| PA12                            |                          71 | I/O                                | 5VT                                 | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CAN0_TX, USBFS_DP, EVENTOUT                                       | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CAN0_TX, USBFS_DP, EVENTOUT                                       | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CAN0_TX, USBFS_DP, EVENTOUT                                       | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CAN0_TX, USBFS_DP, EVENTOUT                                       |
| PA13                            |                          72 | I/O                                | 5VT                                 | Default: J1MS, SWDIO, PA13 Alternate: EVENTOUT                                                                                | Default: J1MS, SWDIO, PA13 Alternate: EVENTOUT                                                                                | Default: J1MS, SWDIO, PA13 Alternate: EVENTOUT                                                                                | Default: J1MS, SWDIO, PA13 Alternate: EVENTOUT                                                                                |
| NC                              |                          73 | -                                  | -                                   | -                                                                                                                             | -                                                                                                                             | -                                                                                                                             | -                                                                                                                             |
| VSS                             |                          74 | P                                  | -                                   | Default: VSS                                                                                                                  | Default: VSS                                                                                                                  | Default: VSS                                                                                                                  | Default: VSS                                                                                                                  |
| VDD                             |                          75 | P                                  | -                                   | Default: VDD                                                                                                                  | Default: VDD                                                                                                                  | Default: VDD                                                                                                                  | Default: VDD                                                                                                                  |
| PA14                            |                          76 | I/O                                | 5VT                                 | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                                | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                                | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                                | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                                |
| PA15                            |                          77 | I/O                                | 5VT                                 | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI0_NSS, SPI2_NSS, I2S2_VS, USART0_TX, EVENTOUT                       | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI0_NSS, SPI2_NSS, I2S2_VS, USART0_TX, EVENTOUT                       | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI0_NSS, SPI2_NSS, I2S2_VS, USART0_TX, EVENTOUT                       | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI0_NSS, SPI2_NSS, I2S2_VS, USART0_TX, EVENTOUT                       |
| PC10                            |                          78 | I/O                                | 5VT                                 | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                    | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                    | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                    | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                    |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p33_pic1.png)

Logo

| GD32F405Vx LQFP100 - Pin Name   |   GD32F405Vx LQFP100 - Pins | GD32F405Vx LQFP100 - Pin Type(1)   | GD32F405Vx LQFP100 - I/O Level(2)   | GD32F405Vx LQFP100 - Functions description                                                                               | GD32F405Vx LQFP100 - Functions description                                                                               | GD32F405Vx LQFP100 - Functions description                                                                               |
|---------------------------------|-----------------------------|------------------------------------|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|
| PC11                            |                          79 | I/O                                | 5VT                                 | Default: PC11 Alternate: I2S2_ADD_SD, SPI2_MISO, USART2_RX, UART3_RX, SDIO_D3, DCI_D4, EVENTOUT                          | Default: PC11 Alternate: I2S2_ADD_SD, SPI2_MISO, USART2_RX, UART3_RX, SDIO_D3, DCI_D4, EVENTOUT                          | Default: PC11 Alternate: I2S2_ADD_SD, SPI2_MISO, USART2_RX, UART3_RX, SDIO_D3, DCI_D4, EVENTOUT                          |
| PC12                            |                          80 | I/O                                | 5VT                                 | Default: PC12 Alternate: I2C1_SDA, SPI2_MOSI, I2S2_SD, USART2_CK, UART4_TX, SDIO_CK, DCI_D9, EVENTOUT                    | Default: PC12 Alternate: I2C1_SDA, SPI2_MOSI, I2S2_SD, USART2_CK, UART4_TX, SDIO_CK, DCI_D9, EVENTOUT                    | Default: PC12 Alternate: I2C1_SDA, SPI2_MOSI, I2S2_SD, USART2_CK, UART4_TX, SDIO_CK, DCI_D9, EVENTOUT                    |
| PD0                             |                          81 | I/O                                | 5VT                                 | Default: PD0 Alternate: SPI2_MOSI, I2S2_SD, CAN0_RX, EVENTOUT                                                            | Default: PD0 Alternate: SPI2_MOSI, I2S2_SD, CAN0_RX, EVENTOUT                                                            | Default: PD0 Alternate: SPI2_MOSI, I2S2_SD, CAN0_RX, EVENTOUT                                                            |
| PD1                             |                          82 | I/O                                | 5VT                                 | Default: PD1 Alternate: SPI1_NSS, I2S1_WS, CAN0_TX, EVENTOUT                                                             | Default: PD1 Alternate: SPI1_NSS, I2S1_WS, CAN0_TX, EVENTOUT                                                             | Default: PD1 Alternate: SPI1_NSS, I2S1_WS, CAN0_TX, EVENTOUT                                                             |
| PD2                             |                          83 | I/O                                | 5VT                                 | Default: PD2 Alternate: TIMER2_ETI, UART4_RX, SDIO_CMD, DCI_D11, EVENTOUT                                                | Default: PD2 Alternate: TIMER2_ETI, UART4_RX, SDIO_CMD, DCI_D11, EVENTOUT                                                | Default: PD2 Alternate: TIMER2_ETI, UART4_RX, SDIO_CMD, DCI_D11, EVENTOUT                                                |
| PD3                             |                          84 | I/O                                | 5VT                                 | Default: SPI1_SCK, I2S1_CK, USART1_CTS, DCI_D5, EVENTOUT                                                                 | Default: SPI1_SCK, I2S1_CK, USART1_CTS, DCI_D5, EVENTOUT                                                                 | Default: SPI1_SCK, I2S1_CK, USART1_CTS, DCI_D5, EVENTOUT                                                                 |
| PD4                             |                          85 | I/O                                | 5VT                                 | Default: PD4 Alternate: USART1_RTS, EVENTOUT                                                                             | Default: PD4 Alternate: USART1_RTS, EVENTOUT                                                                             | Default: PD4 Alternate: USART1_RTS, EVENTOUT                                                                             |
| PD5                             |                          86 | I/O                                | 5VT                                 | Default: PD5 Alternate: USART1_TX, EVENTOUT                                                                              | Default: PD5 Alternate: USART1_TX, EVENTOUT                                                                              | Default: PD5 Alternate: USART1_TX, EVENTOUT                                                                              |
| PD6                             |                          87 | I/O                                | 5VT                                 | Default: SPI2_MOSI, I2S2_SD, USART1_RX, DCI_D10, EVENTOUT                                                                | Default: SPI2_MOSI, I2S2_SD, USART1_RX, DCI_D10, EVENTOUT                                                                | Default: SPI2_MOSI, I2S2_SD, USART1_RX, DCI_D10, EVENTOUT                                                                |
| PD7                             |                          88 | I/O                                | 5VT                                 | Default: PD7 Alternate: USART1_CK, EVENTOUT                                                                              | Default: PD7 Alternate: USART1_CK, EVENTOUT                                                                              | Default: PD7 Alternate: USART1_CK, EVENTOUT                                                                              |
| PB3                             |                          89 | I/O                                | 5VT                                 | Default: JTDO, PB3 Alternate: TRACESWO, TIMER1_CH1, SPI0_SCK, SPI2_SCK, I2S2_CK, USART0_RX, I2C1_SDA, EVENTOUT           | Default: JTDO, PB3 Alternate: TRACESWO, TIMER1_CH1, SPI0_SCK, SPI2_SCK, I2S2_CK, USART0_RX, I2C1_SDA, EVENTOUT           | Default: JTDO, PB3 Alternate: TRACESWO, TIMER1_CH1, SPI0_SCK, SPI2_SCK, I2S2_CK, USART0_RX, I2C1_SDA, EVENTOUT           |
| PB4                             |                          90 | I/O                                | 5VT                                 | Default: NJTRST, PB4 Alternate: TIMER2_CH0, SPI0_MISO, SPI2_MISO, I2S2_ADD_SD, I2C2_SDA, SDIO_D0, EVENTOUT, I2C0_TXFRAME | Default: NJTRST, PB4 Alternate: TIMER2_CH0, SPI0_MISO, SPI2_MISO, I2S2_ADD_SD, I2C2_SDA, SDIO_D0, EVENTOUT, I2C0_TXFRAME | Default: NJTRST, PB4 Alternate: TIMER2_CH0, SPI0_MISO, SPI2_MISO, I2S2_ADD_SD, I2C2_SDA, SDIO_D0, EVENTOUT, I2C0_TXFRAME |
| PB5                             |                          91 | I/O                                | 5VT                                 | Default: PB5 Alternate: TIMER2_CH1, I2C0_SMBA, SPI0_MOSI, SPI2_MOSI, I2S2_SD, CAN1_RX, USBHS_ULPI_D7, DCI_D10, EVENTOUT  | Default: PB5 Alternate: TIMER2_CH1, I2C0_SMBA, SPI0_MOSI, SPI2_MOSI, I2S2_SD, CAN1_RX, USBHS_ULPI_D7, DCI_D10, EVENTOUT  | Default: PB5 Alternate: TIMER2_CH1, I2C0_SMBA, SPI0_MOSI, SPI2_MOSI, I2S2_SD, CAN1_RX, USBHS_ULPI_D7, DCI_D10, EVENTOUT  |
| PB6                             |                          92 | I/O                                | 5VT                                 | Default: PB6 Alternate: TIMER3_CH0, I2C0_SCL, USART0_TX, CAN1_TX, DCI_D5, EVENTOUT                                       | Default: PB6 Alternate: TIMER3_CH0, I2C0_SCL, USART0_TX, CAN1_TX, DCI_D5, EVENTOUT                                       | Default: PB6 Alternate: TIMER3_CH0, I2C0_SCL, USART0_TX, CAN1_TX, DCI_D5, EVENTOUT                                       |
| PB7                             |                          93 | I/O                                | 5VT                                 | Default: PB7 Alternate: TIMER3_CH1, I2C0_SDA, USART0_RX,                                                                 | Default: PB7 Alternate: TIMER3_CH1, I2C0_SDA, USART0_RX,                                                                 | Default: PB7 Alternate: TIMER3_CH1, I2C0_SDA, USART0_RX,                                                                 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p34_pic1.png)

Logo

| GD32F405x LQFP100 - Pin Name   |   GD32F405x LQFP100 - Pins | GD32F405x LQFP100 - Pin Type(1)   | GD32F405x LQFP100 - I/O Level(2)   | GD32F405x LQFP100 - Functions description                                                                                    | GD32F405x LQFP100 - Functions description                                                                                    |
|--------------------------------|----------------------------|-----------------------------------|------------------------------------|------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
|                                |                            |                                   |                                    | DCI_SYNC, EVENTOUT                                                                                                           | DCI_SYNC, EVENTOUT                                                                                                           |
| BOOT0                          |                         94 | I/O                               | 5VT                                | Default: BOOT0                                                                                                               | Default: BOOT0                                                                                                               |
| PB8                            |                         95 | I/O                               | 5VT                                | Default: PB8 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER3_CH2, TIMER9_CH0, I2C0_SCL, CAN0_RX, SDIO_D4, DCI_D6, EVENTOUT         | Default: PB8 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER3_CH2, TIMER9_CH0, I2C0_SCL, CAN0_RX, SDIO_D4, DCI_D6, EVENTOUT         |
| PB9                            |                         96 | I/O                               | 5VT                                | Default: PB9 Alternate: TIMER1_CH1, TIMER3_CH3, TIMER10_CH0, I2C0_SDA, SPI1_NSS, I2S1_WS, CAN0_TX, SDIO_D5, DCL_D7, EVENTOUT | Default: PB9 Alternate: TIMER1_CH1, TIMER3_CH3, TIMER10_CH0, I2C0_SDA, SPI1_NSS, I2S1_WS, CAN0_TX, SDIO_D5, DCL_D7, EVENTOUT |
| PE0                            |                         97 | I/O                               | 5VT                                | Default: PE0 Alternate: TIMER3_ETI, DCI_D2, EVENTOUT                                                                         | Default: PE0 Alternate: TIMER3_ETI, DCI_D2, EVENTOUT                                                                         |
| PE1                            |                         98 | I/O                               | 5VT                                | Default: PE1 Alternate: TIMER0_CH1_ON, DCI_D3, EVENTOUT                                                                      | Default: PE1 Alternate: TIMER0_CH1_ON, DCI_D3, EVENTOUT                                                                      |
| VSS                            |                         99 | P                                 | -                                  | Default: VSS                                                                                                                 | Default: VSS                                                                                                                 |
| VDD                            |                        100 | P                                 | -                                  | Default: VDD                                                                                                                 | Default: VDD                                                                                                                 |

## Notes:

- (1) Type: I = input, O = output, P = power.
- (2) I/O Level: 5VT = 5 V tolerant.

## 2.6.3. GD32F405x VBA100 pin definitions

Table 2-5. GD32F405Vx BGA100 pin definitions

| GD32F405Vx BGA100 - Pin Name   | GD32F405Vx BGA100 - Pins   | GD32F405Vx BGA100 - Pin Type(1)   | GD32F405Vx BGA100 - I/O Level(2)   | GD32F405Vx BGA100 - Functions description                                | GD32F405Vx BGA100 - Functions description                                |
|--------------------------------|----------------------------|-----------------------------------|------------------------------------|--------------------------------------------------------------------------|--------------------------------------------------------------------------|
| PE2                            | B2                         | I/O                               | 5VT                                | Default: PE2 Alternate: EVENTOUT                                         | Default: PE2 Alternate: EVENTOUT                                         |
| PE3                            | A1                         | I/O                               | 5VT                                | Default: PE3 Alternate: EVENTOUT                                         | Default: PE3 Alternate: EVENTOUT                                         |
| PE4                            | B1                         | I/O                               | 5VT                                | Default: PE4 Alternate: DCI_D4, EVENTOUT                                 | Default: PE4 Alternate: DCI_D4, EVENTOUT                                 |
| PE5                            | C2                         | I/O                               | 5VT                                | Default: PE5 Alternate: TIMER8_CH0, DCI_D6, EVENTOUT                     | Default: PE5 Alternate: TIMER8_CH0, DCI_D6, EVENTOUT                     |
| PE6                            | D2                         | I/O                               | 5VT                                | Default: PE6 Alternate: TIMER8_CH1, DCI_D7, EVENTOUT                     | Default: PE6 Alternate: TIMER8_CH1, DCI_D7, EVENTOUT                     |
| VBAT                           | E2                         | P                                 | -                                  | Default: VBAT                                                            | Default: VBAT                                                            |
| PC13-TAMPER-RTC                | C1                         | I/O                               | 5VT                                | Default: PC13 Alternate: EVENTOUT Additional: RTC_TAMP0, RTC_OUT, RTC_TS | Default: PC13 Alternate: EVENTOUT Additional: RTC_TAMP0, RTC_OUT, RTC_TS |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p35_pic1.png)

Logo

| Pin Name       | Pins   | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                               |
|----------------|--------|---------------|----------------|-------------------------------------------------------------------------------------------------------------------------------------|
| PC14-OSC32IN   | D1     | I/O           | 5VT            | Default: PC14 Alternate: EVENTOUT Additional: OSC32IN                                                                               |
| PC15-OSC32OU T | E1     | I/O           | 5VT            | Default: PC15 Alternate: EVENTOUT Additional: OSC32OUT                                                                              |
| VSS            | F2     | P             | -              | Default: VSS                                                                                                                        |
| VDD            | G2     | P             | -              | Default: VDD                                                                                                                        |
| PH0/OSCI N     | E1     | I/O           | 5VT            | Default: PH0, OSCIN Alternate: EVENTOUT Additional: OSCIN                                                                           |
| PH1/OSC OUT    | G1     | I/O           | 5VT            | Default: PH1, OSCOUT Alternate: EVENTOUT Additional: OSCOUT                                                                         |
| NRST           | H2     | -             | -              | Default: NRST                                                                                                                       |
| PC0            | H1     | I/O           | 5VT            | Default: PC0 Alternate: USBHS_ULPI_STP, EVENTOUT Additional: ADC012_IN10                                                            |
| PC1            | J2     | I/O           | 5VT            | Default: PC1 Alternate: SPI12_MOSI, I2S2_SD, SPI1_MOSI, I2S1_SD, EVENTOUT Additional: ADC012_IN11                                   |
| PC2            | J3     | I/O           | 5VT            | Default: PC2 Alternate: SPI1_MISO, I2S1_ADD_SD, USBHS_ULPI_DIR, EVENTOUT Additional: ADC012_IN12                                    |
| PC3            | K2     | I/O           | 5VT            | Default: PC3 Alternate: SPI1_MOSI, I2S1_SD, USBHS_ULPI_NXT, EVENTOUT Additional: ADC012_IN13                                        |
| VSSA           | J1     | P             | -              | Default: VSSA                                                                                                                       |
| VREFN          | K1     | P             | -              | Default: VREFN                                                                                                                      |
| VREFP          | L1     | P             | -              | Default: VREFP                                                                                                                      |
| VDDA           | M1     | P             | -              | Default: VDDA                                                                                                                       |
| PA0-WKUP       | L2     | I/O           | 5VT            | Default: PA0 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER4_CH0, TIMER7_ETI, USART1_CTS, UART3_TX, EVENTOUT Additional: ADC012_IN0, WKUP |
| PA1            | M2     | I/O           | 5VT            | Default: PA1 Alternate: TIMER1_CH1, TIMER4_CH1, USART1_RTS,                                                                         |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p36_pic1.png)

Logo

| Pin Name   | Pins   | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                                  |
|------------|--------|---------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | UART3_RX, EVENTOUT Additional: ADC012_IN1                                                                                                              |
| PA2        | K3     | I/O           | 5VT            | Default: PA2 Alternate: TIMER1_CH2, TIMER4_CH2, TIMER8_CH0, I2S_CKIN, USART1_TX, EVENTOUT Additional: ADC012_IN2                                       |
| PA3        | L3     | I/O           | 5VT            | Default: PA3 Alternate: TIMER1_CH3, TIMER4_CH3, TIMER8_CH1, I2S1_MCK, USART1_RX, USBHS_ULPI_D0, EVENTOUT Additional: ADC012_IN3                        |
| NC         | E3     | -             | -              | -                                                                                                                                                      |
| PA4        | M3     | I/O           |                | Default: PA4 Alternate: SPI0_NSS, SPI2_NSS, I2S2_WS, USART1_CK, USBHS_SOF, DCI_HSYNC, EVENTOUT Additional: ADC01_IN4, DAC0_OUT0                        |
| PA5        | K4     | I/O           |                | Default: PA5 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER7_CH0_ON, SPI0_SCK, USBHS_ULPI_CK, EVENTOUT Additional: ADC01_IN5, DAC0_OUT1                      |
| PA6        | L4     | I/O           | 5VT            | Default: PA6 Alternate: TIMER0_BRKIN, TIMER2_CH0, TIMER7_BRKIN, SPI0_MISO, I2S1_MCK, TIMER12_CH0, SDIO_CMD, DCI_PIXCLK, EVENTOUT Additional: ADC01_IN6 |
| PA7        | M4     | I/O           | 5VT            | Default: PA7 Alternate: TIMER0_CH0_ON, TIMER2_CH1, TIMER7_CH0_ON, TIMER3_CH0, EVENTOUT Additional: ADC01_IN7                                           |
| PC4        | K5     | I/O           | 5VT            | Default: PC4 Alternate: EVENTOUT Additional: ADC01_IN14                                                                                                |
| PC5        | L5     | I/O           | 5VT            | Default: PC5 Alternate: USART2_RX, EVENTOUT Additional: ADC01_IN15                                                                                     |
| PB0        | M5     | I/O           | 5VT            | Default: PB0 Alternate: TIMER0_CH1_ON, TIMER2_CH2, TIMER7_CH1_ON, SPI2_MOSI, I2S2_SD, USBHS_ULPI_D1, SDIO_D1, EVENTOUT Additional: ADC01_IN8, IREF     |
| PB1        | M6     | I/O           | 5VT            | Default: PB1                                                                                                                                           |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p37_pic1.png)

Logo

| Pin Name   | Pins   | Pin Type(1)   | I/O Level(2)                                                                                                | Functions description                                                                                                      |
|------------|--------|---------------|-------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
|            |        |               | Alternate: TIMER0_CH2_ON, TIMER2_CH3, TIMER7_CH2_ON, USBHS_ULPI_D2, SDIO_D2, EVENTOUT Additional: ADC01_IN9 | Alternate: TIMER0_CH2_ON, TIMER2_CH3, TIMER7_CH2_ON, USBHS_ULPI_D2, SDIO_D2, EVENTOUT                                      |
| PB2        | L6     | I/O           | 5VT                                                                                                         | Default: PB2, BOOT1 Alternate: TIMER1_CH3, SPI2_MOSI, I2S2_SD, USBHS_ULPI_D4, SDIO_CK, EVENTOUT                            |
| PE7        | M7     | I/O           | 5VT                                                                                                         | Default: PE7 Alternate: TIMER0_ETI, EVENTOUT                                                                               |
| PE8        | L7     | I/O           | 5VT                                                                                                         | Default: PE8 Alternate: TIMER0_CH0_ON, EVENTOUT                                                                            |
| PE9        | M8     | I/O           | 5VT                                                                                                         | Default: PE9 Alternate: TIMER0_CH0, EVENTOUT                                                                               |
| PE10       | L8     | I/O           | 5VT                                                                                                         | Default: PE10 Alternate: TIMER0_CH1_ON, EVENTOUT                                                                           |
| PE11       | M9     | I/O           | 5VT                                                                                                         | Default: PE11 Alternate:TIMER0_CH1, EVENTOUT                                                                               |
| PE12       | L9     | I/O           | 5VT                                                                                                         | Default: PE12 Alternate:TIMER0_CH2_ON, EVENTOUT                                                                            |
| PE13       | M10    | I/O           | 5VT                                                                                                         | Default: PE13 Alternate: TIMER0_CH2, EVENTOUT                                                                              |
| PE14       | M11    | I/O           | 5VT                                                                                                         | Default: PE14 Alternate: TIMER0_CH3, EVENTOUT                                                                              |
| PE15       | M12    | I/O           | 5VT                                                                                                         | Default: PE15 Alternate: TIMER0_BRKIN, EVENTOUT                                                                            |
| PB10       | L10    | I/O           | 5VT                                                                                                         | Default: PB10 Alternate: TIMER1_CH2, I2C1_SCL, SPI1_SCK, I2S1_CK, I2S2_MCK, USART2_TX, USBHS_ULPI_D3, SDIO_D7, EVENTOUT    |
| PB11       | K9     | I/O           | 5VT                                                                                                         | Default: PB11 Alternate: TIMER1_CH3, I2C1_SDA, I2S_CKIN, USART2_RX, USBHS_ULPI_D4, EVENTOUT                                |
| NC         | L11    | -             | -                                                                                                           | -                                                                                                                          |
| VSS        | F12    | P             | -                                                                                                           | Default: VSS                                                                                                               |
| VDD        | G12    | P             | -                                                                                                           | Default: VDD                                                                                                               |
| PB12       | L12    | I/O           | 5VT                                                                                                         | Default: PB12 Alternate: TIMER0_BRKIN, I2C1_SMBA, SPI1_NSS, I2S1_WS, USART2_CK, CAN1_RX, USBHS_ULPI_D5, USBHS_ID, EVENTOUT |
| PB13       | K12    | I/O           | 5VT                                                                                                         | Default: PB13 Alternate: TIMER0_CH0_ON, SPI1_SCK, I2S1_CK,                                                                 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p38_pic1.png)

Logo

| Pin Name   | Pins   | Pin Type(1)   | I/O Level(2)                                                                      | Functions description                                                                                                      |
|------------|--------|---------------|-----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
|            |        |               | USART2_CTS, CAN1_TX, USBHS_ULPI_D6, EVENTOUT, I2C1_TXFRAME Additional: USBHS_VBUS |                                                                                                                            |
| PB14       | K11    | I/O           | 5VT                                                                               | Default: PB14 Alternate: TIMER0_CH1_ON, TIMER7_CH1_ON, SPI1_MISO, I2S1_ADD_SD, USART2_RTS, TIMER11_CH0, USBHS_DM, EVENTOUT |
| PB15       | K10    | I/O           | 5VT                                                                               | Default: PB15 Alternate: RTC_REFIN, TIMER0_CH2_ON, TIMER7_CH2_ON, SPI1_MOSI, I2S1_SD, TIMER11_CH1, USBHS_DP, EVENTOUT      |
| PD9        | K8     | I/O           | 5VT                                                                               | Default: PD9 Alternate: USART2_RX, EVENTOUT                                                                                |
| PD10       | J12    | I/O           | 5VT                                                                               | Default: PD10 Alternate: USART2_CK, EVENTOUT                                                                               |
| PD11       | J11    | I/O           | 5VT                                                                               | Default: PD11 Alternate: USART2_CTS, EVENTOUT                                                                              |
| PD12       | J10    | I/O           | 5VT                                                                               | Default: PD12 Alternate: TIMER3_CH0, USART2_RTS, EVENTOUT                                                                  |
| PD13       | H12    | I/O           | 5VT                                                                               | Default: PD13 Alternate: TIMER3_CH1, EVENTOUT                                                                              |
| PD14       | H11    | I/O           | 5VT                                                                               | Default: PD14 Alternate: TIMER3_CH2, EVENTOUT                                                                              |
| PD15       | H10    | I/O           | 5VT                                                                               | Default: PD15 Alternate: TIMER3_CH3, EVENTOUT, CTC_SYNC                                                                    |
| PC6        | E12    | I/O           | 5VT                                                                               | Default: PC6 Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                             |
| PC7        | E11    | I/O           | 5VT                                                                               | Default: PC7 Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT          |
| PC8        | E10    | I/O           | 5VT                                                                               | Default: PC8 Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                       |
| PC9        | D12    | I/O           | 5VT                                                                               | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CKIN, SDIO_D1, DCI_D3, EVENTOUT                     |
| PA8        | D11    | I/O           | 5VT                                                                               | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                   |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p39_pic1.png)

Logo

| Pin Name   | Pins   | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                         |
|------------|--------|---------------|----------------|-------------------------------------------------------------------------------------------------------------------------------|
| PA9        | D10    | I/O           | 5VT            | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMBA, SPI1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS |
| PA10       | C12    | I/O           | 5VT            | Default: PA10 Alternate: TIMER0_CH2, USART0_RX, USBFS_ID, DCI_D1, EVENOUT, I2C2_TXFRAME                                       |
| PA11       | B12    | I/O           | 5VT            | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CAN0_RX, USBFS_DM, EVENTOUT                                       |
| PA12       | A12    | I/O           | 5VT            | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CAN0_TX, USBFS_DP, EVENTOUT                                       |
| PA13       | A11    | I/O           | 5VT            | Default: JTMS, SWDIO, PA13 Alternate: EVENTOUT                                                                                |
| NC         | C11    | -             | -              | -                                                                                                                             |
| VSS        | F11    | P             | -              | Default: VSS                                                                                                                  |
| VDD        | G11    | P             | -              | Default: VDD                                                                                                                  |
| PA14       | A10    | I/O           | 5VT            | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                                |
| PA15       | A9     | I/O           | 5VT            | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI10_NSS, SPI2_NSS, I2S2_WS, USART0_TX, EVENTOUT                      |
| PC10       | B11    | I/O           | 5VT            | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                    |
| PC11       | C10    | I/O           | 5VT            | Default: PC11 Alternate: I2S2_ADD_SD, SPI2_MISO, USART2_RX, UART3_RX, SDIO_D3, DCI_D4, EVENTOUT                               |
| PC12       | B10    | I/O           | 5VT            | Default: PC12 Alternate: I2C1_SDA, SPI2_MOSI, I2S2_SD, USART2_CK, UART4_TX, SDIO_CK, DCI_D9, EVENTOUT                         |
| PD0        | C9     | I/O           | 5VT            | Default: PD0 Alternate: SPI2_MOSI, I2S2_SD, CAN0_RX, EVENTOUT                                                                 |
| PD1        | B9     | I/O           | 5VT            | Default: PD1 Alternate: SPI1_NSS, I2S1_WS, CAN0_TX, EVENTOUT                                                                  |
| PD2        | C8     | I/O           | 5VT            | Default: PD2 Alternate: TIMER2_ETI, UART4_RX, SDIO_CMD, DCI_D11, EVENOUT                                                      |
| PD3        | B8     | I/O           | 5VT            | Default: PD3                                                                                                                  |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p40_pic1.png)

Logo

| Pin Name   | Pins   | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                        |
|------------|--------|---------------|----------------|------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | Alternate: SPI1_SCK, I2S1_CK, USART1_CTS, DCI_D5, EVENTOUT                                                                   |
| PD4        | B7     | I/O           | 5VT            | Default: PD4 Alternate: USART1_RTS, EVENTOUT                                                                                 |
| PD5        | A6     | I/O           | 5VT            | Default: PD5 Alternate: USART1_TX, EVENTOUT                                                                                  |
| PD6        | B6     | I/O           | 5VT            | Default: PD6 Alternate: SPI2_MOSI, I2S2_SD, USART1_RX, DCI_D10, EVENTOUT                                                     |
| PD7        | A5     | I/O           | 5VT            | Default: PD7 Alternate: USART1_CK, EVENTOUT                                                                                  |
| PB3        | A8     | I/O           | 5VT            | Default: JTDO, PB3 Alternate: TRACESWO, TIMER1_CH1, SPI1_SCK, SPI2_SCK, I2S2_CK, USART0_RX, I2C1_SDA, EVENTOUT               |
| PB4        | A7     | I/O           | 5VT            | Default: NJTRST, PB4 Alternate: TIMER2_CH0, SPI0_MISO, SPI2_MISO, I2S2_ADD_SD, I2C2_SDA, SDIO_D0, EVENTOUT, I2C0_TXFRAME     |
| PB5        | C5     | I/O           | 5VT            | Default: PB5 Alternate: TIMER2_CH1, I2C0_SMBA, SPI0_MOSI, SPI2_MOSI, I2S2_SD, CAN1_RX, USBHS_ULPI_D7, DCI_D10, EVENTOUT      |
| PB6        | B5     | I/O           | 5VT            | Default: PB6 Alternate: TIMER3_CH0, I2C0_SCL, USART0_TX, CAN1_TX, DCI_D5, EVENTOUT                                           |
| PB7        | B4     | I/O           | 5VT            | Default: PB7 Alternate: TIMER3_CH1, I2C0_SDA, USART0_RX, DCI_VSYNC, EVENTOUT                                                 |
| BOOT0      | A4     | I/O           | 5VT            | Default: BOOT0                                                                                                               |
| PB8        | A3     | I/O           | 5VT            | Default: PB8 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER3_CH2, TIMER9_CH0, I2C0_SCL, CAN0_RX, SDIO_D4, DCI_D6, EVENTOUT         |
| PB9        | B3     | I/O           | 5VT            | Default: PB9 Alternate: TIMER1_CH1, TIMER3_CH3, TIMER10_CH0, I2C0_SDA, SPI1_NSS, I2S1_WS, CAN0_TX, SDIO_D5, DCI_D7, EVENTOUT |
| PE0        | C3     | I/O           | 5VT            | Default: PE0 Alternate: TIMER3_ETI, DCI_D2, EVENTOUT                                                                         |
| PE1        | A2     | I/O           | 5VT            | Default: PE1                                                                                                                 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p41_pic1.png)

Logo

| Pin Name   | Pins   | Pin Type(1)   | I/O Level(2)                               | Functions description   |
|------------|--------|---------------|--------------------------------------------|-------------------------|
|            |        |               | Alternate: TIMER0_CH1_ON, DCI_D3, EVENTOUT |                         |
| VSS        | D3     | P             | -                                          | Default: VSS            |
| PDR_ON     | H3     | P             | -                                          | Default: PDR_ON         |
| VDD        | C4     | P             | -                                          | Default: VDD            |

## Notes:

- (1) Type: I = input, O = output, P = power.
- (2) I/O Level: 5VT = 5 V tolerant.

## 2.6.4. GD32F405Rx LQFP64 pin definitions

Table 2-6. GD32F405Rx LQFP64 pin definitions

| Pin Name        |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                            |
|-----------------|--------|---------------|----------------|--------------------------------------------------------------------------------------------------|
| VBAT            |      1 | P             | -              | Default: VBAT                                                                                    |
| PC13-TAMPER-RTC |      2 | I/O           | 5VT            | Default: PC13 Alternate: EVENTOUT Additional: RTC_TAMP0, RTC_OUT, RTC_TS                         |
| PC14-OSC32IN    |      3 | I/O           | 5VT            | Default: PC14 Alternate: EVENTOUT Additional: OSC32IN                                            |
| PC15-OSC32OU T  |      4 | I/O           | 5VT            | Default: PC15 Alternate: EVENTOUT Additional: OSC32OUT                                           |
| PH0/OSCI N      |      5 | I/O           | 5VT            | Default: PH0, OSCIN Alternate: EVENTOUT Additional: OSCIN                                        |
| PH1/OSC OUT     |      6 | I/O           | 5VT            | Default: PH1, OSCOUT Alternate: EVENTOUT Additional: OSCOUT                                      |
| NRST            |      7 | -             | -              | Default: NRST                                                                                    |
| PC0             |      8 | I/O           | 5VT            | Default: PC0 Alternate: USBHS_ULPI_STP, EVENTOUT Additional: ADC012_IN10                         |
| PC1             |      9 | I/O           | 5VT            | Default: PC1 Alternate: SPI2_MOSI, I2S2_SD, SPI1_MOSI, I2S1_SD, EVENTOUT Additional: ADC012_IN11 |
| PC2             |     10 | I/O           | 5VT            | Default: PC2 Alternate: SPI1_MISO, I2S1_ADD_SD, USBHS_ULPI_DIR,                                  |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p42_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                                                  |
|------------|--------|---------------|----------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | EVENTOUT Additional: ADC012_IN12                                                                                                                       |
| PC3        |     11 | I/O           | 5VT            | Default: PC3 Alternate: SPI1_MOSI, I2S1_SD, USBHS_ULPI_NXT, EVENTOUT Additional: ADC012_IN13                                                           |
| VSSA       |     12 | P             | -              | Default: VSSA                                                                                                                                          |
| VDDA       |     13 | P             | -              | Default: VDDA                                                                                                                                          |
| PA0-WKUP   |     14 | I/O           | 5VT            | Default: PA0 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER4_CH0, TIMER7_ETI, USART1_CTS, UART3_TX, EVENTOUT Additional: ADC012_IN0, WKUP                    |
| PA1        |     15 | I/O           | 5VT            | Default: PA1 Alternate: TIMER1_CH1, TIMER4_CH1, USART1_RTS, UART3_RX, EVENTOUT Additional: ADC012_IN1                                                  |
| PA2        |     16 | I/O           | 5VT            | Default: PA2 Alternate: TIMER1_CH2, TIMER4_CH2, TIMER8_CH0, I2S_CKIN, USART1_TX, EVENTOUT Additional: ADC012_IN2                                       |
| PA3        |     17 | I/O           | 5VT            | Default: PA3 Alternate: TIMER1_CH3, TIMER4_CH3, TIMER8_CH1, I2S1_MCK, USART1_RX, USBHS_ULPI_D0, EVENTOUT Additional: ADC012_IN3                        |
| VSS        |     18 | P             | -              | Default: VSS                                                                                                                                           |
| VDD        |     19 | P             | -              | Default: VDD                                                                                                                                           |
| PA4        |     20 | I/O           |                | Default: PA4 Alternate: SPI0_NSS, SPI2_NSS, I2S2_WS, USART1_CK, USBHS_SOF, DCI_HSYNC, EVENTOUT Additional: ADC01_IN4, DAC0_OUT0                        |
| PA5        |     21 | I/O           |                | Default: PA5 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER7_CH0_ON, SPI0_SCK, USBHS_ULPI_CK, EVENTOUT Additional: ADC01_IN5, DAC0_OUT1                      |
| PA6        |     22 | I/O           | 5VT            | Default: PA6 Alternate: TIMER0_BRKIN, TIMER2_CH0, TIMER7_BRKIN, SPI0_MISO, I2S1_MCK, TIMER12_CH0, SDIO_CMD, DCI_PIXCLK, EVENTOUT Additional: ADC01_IN6 |
| PA7        |     23 | I/O           | 5VT            | Default: PA7                                                                                                                                           |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p43_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)                                                                                                 | Functions description                                                                                                                              |
|------------|--------|---------------|--------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|
|            |        |               | Alternate: TIMER0_CH0_ON, TIMER2_CH1, TIMER7_CH0_ON, SPI10_MOSI, TIMER13_CH0, EVENTOUT Additional: ADC01_IN7 | Alternate: TIMER0_CH0_ON, TIMER2_CH1, TIMER7_CH0_ON, SPI10_MOSI, TIMER13_CH0, EVENTOUT                                                             |
| PC4        |     24 | I/O           | 5VT                                                                                                          | Default: PC4 Alternate: EVENTOUT Additional: ADC01_IN14                                                                                            |
| PC5        |     25 | I/O           | 5VT                                                                                                          | Default: PC5 Alternate: USART2_RX, EVENTOUT Additional: ADC01_IN15                                                                                 |
| PB0        |     26 | I/O           | 5VT                                                                                                          | Default: PB0 Alternate: TIMER0_CH1_ON, TIMER2_CH2, TIMER7_CH1_ON, SPI2_MOSI, I2S2_SD, USBHS_ULPI_D1, SDIO_D1, EVENTOUT Additional: ADC01_IN8, IREF |
| PB1        |     27 | I/O           | 5VT                                                                                                          | Default: PB1 Alternate: TIMER0_CH2_ON, TIMER2_CH3, TIMER7_CH2_ON, USBHS_ULPI_D2, SDIO_D2, EVENTOUT Additional: ADC01_IN9                           |
| PB2        |     28 | I/O           | 5VT                                                                                                          | Default: PB2, BOOT1 Alternate: TIMER1_CH3, SPI2_MOSI, I2S2_SD, USBHS_ULPI_D4, SDIO_CK, EVENTOUT                                                    |
| PB10       |     29 | I/O           | 5VT                                                                                                          | Default: PB10 Alternate: TIMER1_CH2, I2C1_SCL, SPI1_SCK, I2S1_CK, I2S2_MCK, USART2_TX, USBHS_ULPI_D3, SDIO_D7, EVENTOUT                            |
| PB11       |     30 | I/O           | 5VT                                                                                                          | Default: PB11 Alternate: TIMER1_CH3, I2C1_SDA, I2S_CKIN, USART2_RX, USBHS_ULPI_D4, EVENTOUT                                                        |
| NC         |     31 | -             | -                                                                                                            | -                                                                                                                                                  |
| VDD        |     32 | P             | -                                                                                                            | Default: VDD                                                                                                                                       |
| PB12       |     33 | I/O           | 5VT                                                                                                          | Default: PB12 Alternate: TIMER0_BRKIN, I2C1_SMBA, SPI1_NSS, I2S1_WS, USART2_CK, CAN1_RX, USBHS_ULPI_D5, USBHS_ID, EVENTOUT                         |
| PB13       |     34 | I/O           | 5VT                                                                                                          | Default: PB13 Alternate: TIMER0_CH0_ON, SPI1_SCK, I2S1_CK, USART2_CTS, CAN1_TX, USBHS_ULPI_D6, EVENTOUT, I2C1_TXFRAME Additional: USBHS_VBUS       |
| PB14       |     35 | I/O           | 5VT                                                                                                          | Default: PB14                                                                                                                                      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p44_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                         |
|------------|--------|---------------|----------------|-------------------------------------------------------------------------------------------------------------------------------|
|            |        |               |                | Alternate: TIMER0_CH1_ON, TIMER7_CH1_ON, SPI1_MISO, I2S1_ADD_SD, USART2_RTS, TIMER11_CH0, USBHS_DM, EVENTOUT                  |
| PB15       |     36 | I/O           | 5VT            | Default: PB15 Alternate: RTC_REFIN, TIMER0_CH2_ON, TIMER7_CH2_ON, SPI1_MOSI, I2S1_SD, TIMER11_CH1, USBHS_DP, EVENTOUT         |
| PC6        |     37 | I/O           | 5VT            | Default: PC6 Alternate: TIMER2_CH0, TIMER7_CH0, I2S1_MCK, USART5_TX, SDIO_D6, DCI_D0, EVENTOUT                                |
| PC7        |     38 | I/O           | 5VT            | Default: PC7 Alternate: TIMER2_CH1, TIMER7_CH1, SPI1_SCK, I2S1_CK, I2S2_MCK, USART5_RX, SDIO_D7, DCI_D1, EVENTOUT             |
| PC8        |     39 | I/O           | 5VT            | Default: PC8 Alternate: TIMER2_CH2, TIMER7_CH2, USART5_CK, SDIO_D0, DCI_D2, EVENTOUT                                          |
| PC9        |     40 | I/O           | 5VT            | Default: PC9 Alternate: CK_OUT1, TIMER2_CH3, TIMER7_CH3, I2C2_SDA, I2S_CKIN, SDIO_D1, DCI_D3, EVENTOUT                        |
| PA8        |     41 | I/O           | 5VT            | Default: PA8 Alternate: CK_OUT0, TIMER0_CH0, I2C2_SCL, USART0_CK, USBFS_SOF, SDIO_D1, EVENTOUT, CTC_SYNC                      |
| PA9        |     42 | I/O           | 5VT            | Default: PA9 Alternate: TIMER0_CH1, I2C2_SMBA, SPI1_SCK, I2S1_CK, USART0_TX, SDIO_D2, DCI_D0, EVENTOUT Additional: USBFS_VBUS |
| PA10       |     43 | I/O           | 5VT            | Default: PA10 Alternate: TIMER0_CH2, USART0_RX, USBFS_ID, DCI_D1, EVENTOUT, I2C2_TXFRAME                                      |
| PA11       |     44 | I/O           | 5VT            | Default: PA11 Alternate: TIMER0_CH3, USART0_CTS, USART5_TX, CAN0_RX, USBFS_DM, EVENTOUT                                       |
| PA12       |     45 | I/O           | 5VT            | Default: PA12 Alternate: TIMER0_ETI, USART0_RTS, USART5_RX, CAN0_TX, USBFS_DP, EVENTOUT                                       |
| PA13       |     46 | I/O           | 5VT            | Default: JTMS, SWDIO, PA13 Alternate: EVENTOUT                                                                                |
| NC         |     47 | -             | -              |                                                                                                                               |
| VDD        |     48 | P             | -              | Default: VDD                                                                                                                  |
| PA14       |     49 | I/O           | 5VT            | Default: JTCK, SWCLK, PA14 Alternate: EVENTOUT                                                                                |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p45_pic1.png)

Logo

| Pin Name   |   Pins | Pin Type(1)   | I/O Level(2)   | Functions description                                                                                                        |
|------------|--------|---------------|----------------|------------------------------------------------------------------------------------------------------------------------------|
| PA15       |     50 | I/O           | 5VT            | Default: JTDI, PA15 Alternate: TIMER1_CH0, TIMER1_ETI, SPI0_NSS, SPI2_NSS, I2S2_VS, USART0_TX, EVENTOUT                      |
| PC10       |     51 | I/O           | 5VT            | Default: PC10 Alternate: SPI2_SCK, I2S2_CK, USART2_TX, UART3_TX, SDIO_D2, DCI_D8, EVENTOUT                                   |
| PC11       |     52 | I/O           | 5VT            | Default: PC11 Alternate: I2S2_ADD_SD, SPI2_MISO, USART2_RX, UART3_RX, SDIO_D3, DCI_D4, EVENTOUT                              |
| PC12       |     53 | I/O           | 5VT            | Default: PC12 Alternate: I2C1_SDA, SPI2_MOSI, I2S2_SD, USART2_CK, UART4_TX, SDIO_CK, DCI_D9, EVENTOUT                        |
| PD2        |     54 | I/O           | 5VT            | Default: PD2 Alternate: TIMER2_ETI, UART4_RX, SDIO_CMD, DCI_D11, EVENTOUT                                                    |
| PB3        |     55 | I/O           | 5VT            | Default: JTDO, PB3 Alternate: TRACESWO, TIMER1_CH1, SPI0_SCK, SPI2_SCK, I2S2_CK, USART0_RX, I2C1_SDA, EVENTOUT               |
| PB4        |     56 | I/O           | 5VT            | Default: NJTRST, PB4 Alternate: TIMER2_CH0, SPI0_MISO, SPI2_MISO, I2S2_ADD_SD, I2C2_SDA, SDIO_D0, EVENTOUT, I2C0_TXFRAME     |
| PB5        |     57 | I/O           | 5VT            | Default: PB5 Alternate: TIMER2_CH1, I2C0_SMBA, SPI0_MOSI, SPI2_MOSI, I2S2_SD, CAN1_RX, USBHS_ULPI_D7, DCI_D10, EVENTOUT      |
| PB6        |     58 | I/O           | 5VT            | Default: PB6 Alternate: TIMER3_CH0, I2C0_SCL, USART0_TX, CAN1_TX, DCI_D5, EVENTOUT                                           |
| PB7        |     59 | I/O           | 5VT            | Default: PB7 Alternate: TIMER3_CH1, I2C0_SDA, USART0_RX, DCI_VSYNC, EVENTOUT                                                 |
| BOOT0      |     60 | I/O           | 5VT            | Default: BOOT0                                                                                                               |
| PB8        |     61 | I/O           | 5VT            | Default: PB8 Alternate: TIMER1_CH0, TIMER1_ETI, TIMER3_CH2, TIMER9_CH0, I2C0_SCL, CAN0_RX, SDIO_D4, DCI_D6, EVENTOUT         |
| PB9        |     62 | I/O           | 5VT            | Default: PB9 Alternate: TIMER1_CH1, TIMER3_CH3, TIMER10_CH0, I2C0_SDA, SPI1_NSS, I2S1_WS, CAN0_TX, SDIO_D5, DCI_D7, EVENTOUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p46_pic1.png)

Logo

| GSD32F405Rx LQFP64 - Pin Name   |   GSD32F405Rx LQFP64 - Pins | GSD32F405Rx LQFP64 - Pin Type(1)   | GSD32F405Rx LQFP64 - I/O Level(2)   | GSD32F405Rx LQFP64 - Functions description   |
|---------------------------------|-----------------------------|------------------------------------|-------------------------------------|----------------------------------------------|
| VSS                             |                          63 | P                                  | -                                   | Default: VSS                                 |
| VDD                             |                          64 | P                                  | -                                   | Default: VDD                                 |

## Notes:

- (1) Type: I = input, O = output, P = power.
- (2) I/O Level: 5VT = 5 V tolerant.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p47_pic1.png)

Logo

## 2.6.5. GD32F405xx pin alternate functions

Table 2-7. Port A alternate functions summary

| Pin Name   | AF0         | AF1                     | AF2         | AF3            | AF4           | AF5                | AF6       | AF7        | AF8       | AF9         | AF10           | AF11      | AF12      | AF13       | AF14     | AF15     |
|------------|-------------|-------------------------|-------------|----------------|---------------|--------------------|-----------|------------|-----------|-------------|----------------|-----------|-----------|------------|----------|----------|
| PA0        |             | TIMER1_C H0/TIMER 1_ETI | TIMER4_C H0 | TIMER7_ETI     |               |                    |           | USART1_CTS | UART3_TX  |             |                |           |           |            |          | EVENTOUT |
| PA1        |             | TIMER1_C H1             | TIMER4_C H1 |                |               |                    |           | USART1_RTS | UART3_RX  |             |                |           |           |            |          | EVENTOUT |
| PA2        |             | TIMER1_C H2             | TIMER4_C H2 | TIMER8_C H0    |               | I2S_CKIN           |           | USART1_TX  |           |             |                |           |           |            |          | EVENTOUT |
| PA3        |             | TIMER1_C H3             | TIMER4_C H3 | TIMER8_C H1    |               | I2S1_MCK           |           | USART1_RX  |           |             | USBHS_U LPI_D0 |           |           |            |          | EVENTOUT |
| PA4        |             |                         |             |                | SPI0_NSS      | SPI0_NSS/ I2S2_WS  | USART1_CK |            |           |             |                | USBHS_S_S | DCI_HSYNC |            | EVENTOUT |          |
| PA5        |             | TIMER1_C H0/TIMER 1_ETI |             | TIMER7_C H0_ON |               | SPI0_SCK           |           |            |           |             | USBHS_U LPI_CK |           |           |            |          | EVENTOUT |
| PA6        |             | TIMER0_B RKIN           | TIMER2_C H0 | TIMER7_B RKIN  |               | SPI0_MISO          | I2S1_MCK  |            |           | TIMER12_CH0 |                |           | SDIO_CM D | DCI_PIXCLK |          | EVENTOUT |
| PA7        |             | TIMER0_C H0_ON          | TIMER2_C H1 | TIMER7_C H0_ON |               | SPI0_MOSI          |           |            |           | TIMER13_CH0 |                |           |           |            |          | EVENTOUT |
| PA8        | CK_OUT0     | TIMER0_C H0             |             |                | I2C2_SCL      |                    |           | USART0_CK  |           | CTC_SYNC    | USBFS_SO       | OF        |           | SDIO_D1    |          | EVENTOUT |
| PA9        |             | TIMER0_C H1             |             |                | I2C2_SMBA     | SPI1_SCK/ I2S1_CK  |           | USART0_TX  |           |             |                |           | SDIO_D2   | DCI_D0     |          | EVENTOUT |
| PA10       |             | TIMER0_C H2             |             |                | I2C2_TXF RAME |                    |           | USART0_RX  |           |             | USBFS_ID       |           |           | DCI_D1     |          | EVENTOUT |
| PA11       |             | TIMER0_C H3             |             |                |               |                    |           | USART0_CTS | USART5_TX | CAN0_RX     | USBFS_DM       |           |           |            |          | EVENTOUT |
| PA12       |             | TIMER0_ETI              |             |                |               |                    |           | USART0_RTS | USART5_RX | CAN0_TX     | USBFS_DP       |           |           |            |          | EVENTOUT |
| PA13       | JTMS/SW DIO |                         |             |                |               |                    |           |            |           |             |                |           |           |            |          | EVENTOUT |
| PA14       | JTCK/SW CLK |                         |             |                |               |                    |           |            |           |             |                |           |           |            |          | EVENTOUT |
| PA15       | JTDI        | TIMER1_C H0/TIMER 1_ETI |             |                | SPI0_NSS      | SPI12_NSS/ I2S2_WS | USART0_TX |            |           |             |                |           |           |            |          | EVENTOUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p48_pic1.png)

Logo

## Table 2-8. Port B alternate functions summary

| Pin Name   | AF0            | AF1                     | AF2         | AF3            | AF4           | AF5                    | AF6                 | AF7                | AF8          | AF9          | AF10          | AF11          | AF12      | AF13      | AF14     | AF15     |          |
|------------|----------------|-------------------------|-------------|----------------|---------------|------------------------|---------------------|--------------------|--------------|--------------|---------------|---------------|-----------|-----------|----------|----------|----------|
| PB0        |                | TIMER0_C H1_ON          | TIMER2_C H2 | TIMER7_C H1_ON |               |                        |                     | SPI2_MOS I/I2S2_SD |              |              | USBHS_ULPI_D1 |               | SDIO_D1   |           |          | EVENTOUT |          |
| PB1        |                | TIMER0_C H2_ON          | TIMER2_C H3 | TIMER7_C H2_ON |               |                        |                     |                    |              |              | USBHS_ULPI_D2 |               | SDIO_D2   |           |          | EVENTOUT |          |
| PB2        |                | TIMER1_C H3             |             |                |               |                        |                     | SPI2_MOS I/I2S2_SD |              |              | USBHS_ULPI_D4 |               | SDIO_CK   |           |          | EVENTOUT |          |
| PB3        | JTDO/TRA CESWO | TIMER1_C H1             |             |                | SPI10_SCK     | SPI12_SCK/ I2S2_CK     |                     | USART0_ RX         |              | I2C1_SDA     |               |               |           |           |          | EVENTOUT |          |
| PB4        | NJTRST         |                         | TIMER2_C H0 |                | I2C0_TXF RAME | SPI10_MISO             | SPI2_MISO I/I2S2_SD |                    | I2C2_SDA     |              |               | SDIO_D0       |           |           |          | EVENTOUT |          |
| PB5        |                |                         | TIMER2_C H1 |                | I2C0_SMB A    | SPI10_MOS I/I2S2_SD    |                     |                    |              | CAN1_RX      | USBHS_ULPI_D7 |               |           | DCI_D10   |          | EVENTOUT |          |
| PB6        |                |                         | TIMER3_C H0 |                | I2C0_SCL      |                        |                     | USART0_ TX         |              | CAN1_TX      |               |               |           | DCI_D5    |          | EVENTOUT |          |
| PB7        |                |                         | TIMER3_C H1 |                | I2C0_SDA      |                        |                     | USART0_ RX         |              |              |               |               |           | DCI_VSYNC |          | EVENTOUT |          |
| PB8        |                | TIMER1_C H0/TIMER 1_ETI | TIMER3_C H2 | TIMER9_CH0     | I2C0_SCL      |                        |                     |                    |              | CAN0_RX      |               |               | SDIO_D4   | DCI_D6    |          | EVENTOUT |          |
| PB9        |                | TIMER1_C H1             | TIMER3_C H3 | TIMER10_CH0    | I2C0_SDA      | SPI1_NSS/ I2S1_WS      |                     |                    |              | CAN0_TX      |               |               | SDIO_D5   | DCI_D7    |          | EVENTOUT |          |
| PB10       |                | TIMER1_C H2             |             |                | I2C1_SCL      | SPI1_SCK/ I2S1_CK      | I2S2_MCK            |                    | USART2_ TX   |              |               | USBHS_ULPI_D3 |           | SDIO_D7   |          |          | EVENTOUT |
| PB11       |                | TIMER1_C H3             |             |                | I2C1_SDA      | I2S_CKIN               |                     | USART2_ RX         |              |              | USBHS_ULPI_D4 |               |           |           |          | EVENTOUT |          |
| PB12       |                | TIMER0_B RKIN           |             |                | I2C1_SMB A    | SPI1_NSS/ I2S1_WS      |                     | USART2_ CK         |              | CAN1_RX      | USBHS_ULPI_D5 |               | USBHS_ID  |           |          | EVENTOUT |          |
| PB13       |                | TIMER0_C H0_ON          |             |                | I2C1_TXF RAME | SPI1_SCK/ I2S1_CK      |                     | USART2_ CTS        |              | CAN1_TX      | USBHS_ULPI_D6 |               |           |           |          | EVENTOUT |          |
| PB14       |                | TIMER0_C H1_ON          |             | TIMER7_C H1_ON |               | SPI1_MISO I2S1_ADD _SD | USART2_ RTS         |                    | TIMER11_ CH0 |              |               | USBHS_M       |           |           | EVENTOUT |          |          |
| PB15       | RTC_REFIN      | TIMER0_C H2_ON          |             | TIMER7_C H2_ON |               | SPI1_MOS I/I2S1_SD     |                     |                    |              | TIMER11_ CH1 |               |               | USBHS_D P |           |          | EVENTOUT |          |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p49_pic1.png)

Logo

## Table 2-9. Port C alternate functions summary

| Pin Name   | AF0     | AF1   | AF2        | AF3        | AF4        | AF5                | AF6               | AF7                | AF8      | AF9       | AF10           | AF11    | AF12    | AF13   | AF14      | AF15      |
|------------|---------|-------|------------|------------|------------|--------------------|-------------------|--------------------|----------|-----------|----------------|---------|---------|--------|-----------|-----------|
| PC0        |         |       |            |            |            |                    |                   |                    |          |           | USBHS_ULPI_STP |         |         |        |           | EVENTOTUT |
| PC1        |         |       |            |            |            | SPI2_MO SI/I2S2_SD |                   | SPI1_MO SI/I2S1_SD |          |           |                |         |         |        |           | EVENTOTUT |
| PC2        |         |       |            |            |            | SPI1_MISO          | I2S1_ADD_SD       |                    |          |           | USBHS_ULPI_DIR |         |         |        |           | EVENTOTUT |
| PC3        |         |       |            |            |            | SPI1_MO SI/I2S1_SD |                   |                    |          |           | USBHS_ULPI_NXT |         |         |        |           | EVENTOTUT |
| PC4        |         |       |            |            |            |                    |                   |                    |          |           |                |         |         |        |           | EVENTOTUT |
| PC5        |         |       |            |            |            |                    |                   | USART2_RX          |          |           |                |         |         |        |           | EVENTOTUT |
| PC6        |         |       | TIMER2_CH0 |            | TIMER7_CH0 |                    | I2S1_MCK          |                    |          | USART5_TX |                |         | SDIO_D6 | DCI_D0 |           | EVENTOTUT |
| PC7        |         |       | TIMER2_CH1 |            | TIMER7_CH1 |                    | SPI1_SCK /I2S1_CK | I2S2_MCK           |          | USART5_RX |                |         | SDIO_D7 | DCI_D1 |           | EVENTOTUT |
| PC8        |         |       | TIMER2_CH2 |            | TIMER7_CH2 |                    |                   |                    |          | USART5_CK |                |         | SDIO_D0 | DCI_D2 |           | EVENTOTUT |
| PC9        | CK_OUT1 |       | TIMER2_CH3 | TIMER7_CH3 | I2C2_SDA   | I2S_CKIN           |                   |                    |          |           |                | SDIO_D1 | DCI_D3  |        | EVENTOTUT |           |
| PC10       |         |       |            |            |            |                    | SPI2_SCK /I2S2_CK | USART2_TX          |          | UART3_TX  |                |         | SDIO_D2 | DCI_D8 |           | EVENTOTUT |
| PC11       |         |       |            |            |            | I2S2_ADD _SD       | SPI2_MISO         | USART2_RX          |          | UART3_RX  |                |         | SDIO_D3 | DCI_D4 |           | EVENTOTUT |
| PC12       |         |       |            |            | I2C1_SDA   |                    | SPI2_MOSI/I2S2_SD | USART2_CK          | UART4_TX |           |                |         | SDIO_CK | DCI_D9 |           | EVENTOTUT |
| PC13       |         |       |            |            |            |                    |                   |                    |          |           |                |         |         |        |           | EVENTOTUT |
| PC14       |         |       |            |            |            |                    |                   |                    |          |           |                |         |         |        |           | EVENTOTUT |
| PC15       |         |       |            |            |            |                    |                   |                    |          |           |                |         |         |        |           | EVENTOTUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p50_pic1.png)

Logo

## Table 2-10. Port D alternate functions summary

| Pin Name   | AF0        | AF1   | AF2         | AF3   | AF4                | AF5   | AF6                | AF7               | AF8      | AF9     | AF10   | AF11   | AF12      | AF13    | AF14   | AF15     |
|------------|------------|-------|-------------|-------|--------------------|-------|--------------------|-------------------|----------|---------|--------|--------|-----------|---------|--------|----------|
| PD0        |            |       |             |       |                    |       | SPI2_MOS I/I2S2_SD |                   |          | CAN0_RX |        |        |           |         |        | EVENTOUT |
| PD1        |            |       |             |       |                    |       |                    | SPI1_NSS/ I2S1_WS |          | CAN0_TX |        |        |           |         |        | EVENTOUT |
| PD2        |            |       | TIMER2_E TI |       |                    |       |                    |                   | UART4_RX |         |        |        | SDIO_CM D | DCI_D11 |        | EVENTOUT |
| PD3        |            |       |             |       | SPI1_SCK/ I2S1_CK  |       | USART1_ CTS        |                   |          |         |        |        |           | DCI_D5  |        | EVENTOUT |
| PD4        |            |       |             |       |                    |       | USART1_ RTS        |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD5        |            |       |             |       |                    |       | USART1_ TX         |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD6        |            |       |             |       | SPI2_MOS I/I2S2_SD |       | USART1_ RX         |                   |          |         |        |        |           | DCI_D10 |        | EVENTOUT |
| PD7        |            |       |             |       |                    |       | USART1_ CK         |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD8        |            |       |             |       |                    |       | USART2_ TX         |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD9        |            |       |             |       |                    |       | USART2_ RX         |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD10       |            |       |             |       |                    |       | USART2_ CK         |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD11       |            |       |             |       |                    |       | USART2_ CTS        |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD12       |            |       | TIMER3_CH0  |       |                    |       |                    | USART2_ RTS       |          |         |        |        |           |         |        | EVENTOUT |
| PD13       |            |       | TIMER3_CH1  |       |                    |       |                    |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD14       |            |       | TIMER3_CH2  |       |                    |       |                    |                   |          |         |        |        |           |         |        | EVENTOUT |
| PD15       | CTC_SYNC C |       | TIMER3_CH3  |       |                    |       |                    |                   |          |         |        |        |           |         |        | EVENTOUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p51_pic1.png)

Logo

## Table 2-11. Port E alternate functions summary

| Pin Name   | AF0   | AF1           | AF2         | AF3        | AF4   | AF5   | AF6   | AF7   | AF8   | AF9   | AF10   | AF11   | AF12   | AF13   | AF14   | AF15     |
|------------|-------|---------------|-------------|------------|-------|-------|-------|-------|-------|-------|--------|--------|--------|--------|--------|----------|
| PE0        |       |               | TIMER3_E TI |            |       |       |       |       |       |       |        |        |        | DCI_D2 |        | EVENTOUT |
| PE1        |       | TIMER0_CH1_ON |             |            |       |       |       |       |       |       |        |        |        | DCI_D3 |        | EVENTOUT |
| PE2        |       |               |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE3        |       |               |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE4        |       |               |             |            |       |       |       |       |       |       |        |        |        | DCI_D4 |        | EVENTOUT |
| PE5        |       |               |             | TIMER8_CH0 |       |       |       |       |       |       |        |        |        | DCI_D6 |        | EVENTOUT |
| PE6        |       |               |             | TIMER8_CH1 |       |       |       |       |       |       |        |        |        | DCI_D7 |        | EVENTOUT |
| PE7        |       | TIMER0_ETI    |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE8        |       | TIMER0_CH0_ON |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE9        |       | TIMER0_CH0    |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE10       |       | TIMER0_CH1_ON |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE11       |       | TIMER0_CH1    |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE12       |       | TIMER0_CH2_ON |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE13       |       | TIMER0_CH2    |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE14       |       | TIMER0_CH3    |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |
| PE15       |       | TIMER0_BRKIN  |             |            |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p52_pic1.png)

Logo

## Table 2-12. Port F alternate functions summary

| Pin Name   | AF0      | AF1   | AF2   | AF3   | AF4           | AF5   | AF6   | AF7   | AF8   | AF9         | AF10   | AF11   | AF12   | AF13    | AF14   | AF15     |
|------------|----------|-------|-------|-------|---------------|-------|-------|-------|-------|-------------|--------|--------|--------|---------|--------|----------|
| PF0        | CTC_SYNC |       |       |       | I2C1_SDA      |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF1        |          |       |       |       | I2C1_SCL      |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF2        |          |       |       |       | I2C1_SMBA     |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF3        |          |       |       |       | I2C1_TXF RAME |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF4        |          |       |       |       |               |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF5        |          |       |       |       |               |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF6        |          |       |       |       | TIMER9_CH0    |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF7        |          |       |       |       | TIMER10_CH0   |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF8        |          |       |       |       |               |       |       |       |       | TIMER12_CH0 |        |        |        |         |        | EVENTOUT |
| PF9        |          |       |       |       |               |       |       |       |       | TIMER13_CH0 |        |        |        |         |        | EVENTOUT |
| PF10       |          |       |       |       |               |       |       |       |       |             |        |        |        | DCI_D11 |        | EVENTOUT |
| PF11       |          |       |       |       |               |       |       |       |       |             |        |        |        | DCI_D12 |        | EVENTOUT |
| PF12       |          |       |       |       |               |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF13       |          |       |       |       |               |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF14       |          |       |       |       |               |       |       |       |       |             |        |        |        |         |        | EVENTOUT |
| PF15       |          |       |       |       |               |       |       |       |       |             |        |        |        |         |        | EVENTOUT |

## Table 2-13. Port G alternate functions summary

| Pin Name   | AF0   | AF1   | AF2   | AF3   | AF4   | AF5   | AF6   | AF7   | AF8   | AF9   | AF10   | AF11   | AF12   | AF13   | AF14   | AF15     |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|--------|--------|--------|--------|----------|
| PG0        |       |       |       |       |       |       |       |       |       |       |        |        |        |        |        | EVENTOUT |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p53_pic1.png)

Logo

## GD32F405xx Datasheet

| Pin Name   | AF0   | AF1   | AF2   | AF3   | AF4   | AF5   | AF6   | AF7   | AF8        | AF9   | AF10   | AF11   | AF12   | AF13   | AF14      | AF15      |           |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|------------|-------|--------|--------|--------|--------|-----------|-----------|-----------|
| PG1        |       |       |       |       |       |       |       |       |            |       |        |        |        |        |           | EVENTOU T |           |
| PG2        |       |       |       |       |       |       |       |       |            |       |        |        |        |        |           | EVENTOU T |           |
| PG3        |       |       |       |       |       |       |       |       |            |       |        |        |        |        |           | EVENTOU T |           |
| PG4        |       |       |       |       |       |       |       |       |            |       |        |        |        |        |           | EVENTOU T |           |
| PG5        |       |       |       |       |       |       |       |       |            |       |        |        |        |        |           | EVENTOU T |           |
| PG6        |       |       |       |       |       |       |       |       |            |       |        |        |        |        | DCI_D12   |           | EVENTOU T |
| PG7        |       |       |       |       |       |       |       |       | USART5_CK  |       |        |        |        |        | DCI_D13   |           | EVENTOU T |
| PG8        |       |       |       |       |       |       |       |       | USART5_RTS |       |        |        |        |        |           | EVENTOU T |           |
| PG9        |       |       |       |       |       |       |       |       | USART5_RX  |       |        |        |        |        | DCI_VSYNC |           | EVENTOU T |
| PG10       |       |       |       |       |       |       |       |       |            |       |        |        |        |        | DCI_D2    |           | EVENTOU T |
| PG11       |       |       |       |       |       |       |       |       |            |       |        |        |        |        | DCI_D3    |           | EVENTOU T |
| PG12       |       |       |       |       |       |       |       |       | USART5_RTS |       |        |        |        |        |           | EVENTOU T |           |
| PG13       |       |       |       |       |       |       |       |       | USART5_CTS |       |        |        |        |        |           | EVENTOU T |           |
| PG14       |       |       |       |       |       |       |       |       | USART5_TX  |       |        |        |        |        |           | EVENTOU T |           |
| PG15       |       |       |       |       |       |       |       |       | USART5_CTS |       |        |        |        |        | DCI_D13   |           | EVENTOU T |

## Table 2-14. Port H alternate functions summary

| Pin Name   | AF0   | AF1   | AF2   | AF3   | AF4   | AF5   | AF6   | AF7   | AF8   | AF9   | AF10   | AF11   | AF12   | AF13   | AF14   | AF15      |
|------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|--------|--------|--------|--------|-----------|
| PH0        |       |       |       |       |       |       |       |       |       |       |        |        |        |        |        | EVENTOU T |
| PH1        |       |       |       |       |       |       |       |       |       |       |        |        |        |        |        | EVENTOU T |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p54_pic1.png)

Logo

## 3. Functional description

## 3.1. Arm® Cortex®-M4 core

The Arm® Cortex®-M4 processor is a high performance embedded processor with DSP instructions which allow efficient signal processing and complex algorithm execution. It brings an efficient, easy-to-use blend of control and signal processing capabilities to meet the digital signal control markets demand. The processor is highly configurable enabling a wide range of implementations from those requiring floating point operations, memory protection and powerful trace technology to cost sensitive devices requiring minimal area, while delivering outstanding computational performance and an advanced system response to interrupts.

32-bit Arm® Cortex®-M4 processor core

- ■ Up to 168 MHz operation frequency
- ■ Single-cycle multiplication and hardware divider
- ■ Floating Point Unit (FPU)
- ■ Integrated DSP instructions
- ■ Integrated Nested Vectored Interrupt Controller (NVIC)
- ■ 24-bit SysTick timer

The Cortex®-M4 processor is based on the Armv7-M architecture and supports both Thumb and Thumb-2 instruction sets. Some system peripherals listed below are also provided by Cortex®-M4:

- ■ Internal Bus Matrix connected with ICode bus, DCode bus, system bus, Private Peripheral Bus (PPB) and debug accesses (AHB-AP)
- ■ Nested Vectored Interrupt Controller (NVIC)
- ■ Flash Patch and Breakpoint (FPB)
- ■ Data Watchpoint and Trace (DWT)
- ■ Instrument Trace Macrocell (ITM)
- ■ Memory Protection Unit (MPU)
- ■ Serial Wire JTAG Debug Port (SWJ-DP)
- ■ Trace Port Interface Unit (TPIU)

## 3.2. On-chip memory

- ■ Up to 3072 Kbytes of Flash memory, including code Flash and data Flash
- ■ The region of the MCU executing instructions without waiting is up to 512K bytes (in case that Flash size equal to 512K, all memory is no waiting time). A long delay when CPU fetches the instructions out of the range.
- ■ 192 KB of SRAM

The Arm® Cortex®-M4 processor is structured in Harvard architecture which can use separate

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p55_pic1.png)

Logo

GD32F405xx Datasheet

buses to fetch instructions and load/store data. 3072 Kbytes of inner Flash at most, which includes code Flash and data Flash is available for storing programs and data, and there is no waiting time within code Flash area when CPU executes instructions. Up to 192 Kbytes of inner SRAM is composed of SRAM0 (112KB) and SRAM1 (16KB) that can be accessed at same time, and including 64 KB of TCP (lightly-coupled memory) data RAM that can be accessed only by the data bus of the Cortex ® -M4 core. The additional 4KB of backup SRAM (BKP SRAM) is implemented in the backup domain, which can keep its content even when the $V_{DD}$ power supply is down. Table 2-2. GD32F405xx memory map shows the memory map of the GD32F405xx series of devices, including Flash, SRAM, peripheral, and other predefined regions.

## 3.3. Clock, reset and supply management

- ■ Internal 16 MHz factory-trimmed RC and external 4 to 32 MHz crystal oscillator
- ■ Internal 48 MHz RC oscillator
- ■ Internal 32 KHz RC calibrated oscillator and external 32.768 KHz crystal oscillator
- ■ Integrated system clock PLL
- ■ 2.6 to 3.6 V application supply and I/Os
- ■ Supply Supervisor: POR (Power On Reset), PDR (Power Down Reset), and low voltage detector (LVD)

The Clock Control Unit (CCU) provides a range of oscillator and clock functions. These include internal RC oscillator and external crystal oscillator, high speed and low speed two types. Several prescalers allow the frequency configuration of the AHB and two APB domains. The maximum frequency of the two AHB domains are 168 MHz. The maximum frequency of the two APB domains including APB1 is 42 MHz and APB2 is 84 MHz. See Figure 2-6. GD32F405xx clock tree for details on the clock tree.

The Reset Control Unit (RCU) controls three kinds of reset: system reset resets the processor core and peripheral IP components. Power-on reset (POR) and power-down reset (PDR) are always active, and ensures proper operation starting from 2.4 V and down to 1.8V. The device remains in reset mode when $V_{DD}$ is below a specified threshold. The embedded low voltage detector (LVD) monitors the power supply, compares it to the voltage threshold and generates an interrupt as a warning message for reading the MCU into security.

Power supply schemes:

- ■ $V_{DD}$ range: 2.6 to 3.6 V, external power supply for I/Os and the internal regulator. Provided externally through VDD pins.
- ■ $V_{SSA}$ : 0V.
- ■ $V_{DDA}$ range: 2.6 to 3.6 V, external analog power supplies for ADC, reset blocks, RCs and PLL. VDDA and VSSA must be connected to VDD and VSS, respectively.
- ■ $V_{BAT}$ range: 1.8 to 3.6 V, power supply for RTC, external clock 32 KHz oscillator and backup registers (through power switch) when $V_{DD}$ is not present.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p56_pic1.png)

Logo

## 3.4. Boot modes

At startup, boot pins are used to select one of three boot options:

- ■ Boot from main Flash memory (default)
- ■ Boot from system memory
- ■ Boot from on-chip SRAM

The boot loader is located in the internal 30KB of information blocks for the boot ROM memory (system memory). It is used to reprogram the Flash memory by using USART0 (PA9 and PA10), USART2 (PB10 and PB11, or PC10 and PC11), and USBFS (PA9, PA10, PA11 and PA12) in device mode. It also can be used to transfer and update the Flash memory code, the data and the vector table sections. In default condition, boot from bank0 of Flash memory is selected. It also supports to boot from bank1 of Flash memory by setting a bit in option bytes.

To ensure system reliability and stability, it is recommended not to connect peripherals that may generate interference signals (such as sensor outputs, watchdog chips, buttons, etc.) to the above-mentioned pins during the hardware design stage, in order to avoid affecting the normal function of the Bootloader and causing abnormal outputs to the connected peripherals.

Note : When booting from system memory, the USART RX pins (PA10/ PB11/PC11) are in input level detection mode. Therefore, unused USART RX pins (PA10/ PB11/PC11) need to be kept at a stable logic level to prevent false triggering.

## 3.5. Power saving modes

The MCU supports three kinds of power saving modes to achieve even lower power consumption. They are sleep mode, deep-sleep mode, and standby mode. These operating modes reduce the power consumption and allow the application to achieve the best balance between the CPU operating time, speed and power consumption.

## ■ Sleep mode

In sleep mode, only the clock of CPU core is off. All peripherals continue to operate and any interrupt/event can wake up the system.

## ■ Deep-sleep mode

In deep-sleep mode, all clocks in the $V_{CORE}$ domain are off, and all of the high speed crystal oscillator (IRC16M, HXTAL) and PLL are disabled. Only the contents of SRAM and registers are retained. Any interrupt or wakeup event from EXTI lines can wake up the system from the deep-sleep mode including the 16 external lines, the RTC alarm, RTC Tamper and TimeStamp event, the LVD output, RTC wakeup and USB wakeup. When exiting the deep-sleep mode, the IRC16M is selected as the system clock.

## ■ Standby mode

In standby mode, the whole $V_{CORE}$ domain is power off, the LDO is shut down, and all of IRC16M, HXTAL and PLL are disabled. The contents of SRAM and registers (except backup registers) are lost. There are four wakeup sources for the standby mode,

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p57_pic1.png)

Logo

GD32F405xx Datasheet

including the external reset from NRST pin, the RTC, the FWDGT reset, and the rising edge on WKUP pin.

## 3.6. Analog to digital converter (ADC)

- ■ 12-bit SAR ADC's conversion rate is up to 2.6 MSPS
- ■ 12-bit, 10-bit, 8-bit or 6-bit configurable resolution
- ■ Hardware oversampling ratio adjustable from 2x to 256x improves resolution to 16-bit
- ■ Input voltage range: V\_REFN to V\_REFP
- ■ Temperature sensor

Up to three 12-bit 2.6 MSPS multi-channel ADCs are integrated in the device. It has a total of 19 multinexed channels: 16 external channels, 1 channel for internal temperature sensor (V\_SENSE), 1 channel for internal reference voltage (V\_REFINT) and 1 channel for external battery power supply (V\_BAT). An on-chip hardware oversampling scheme improves performance while off-loading the related computational burden from the CPU. An analog watchdog block can be used to detect the channels, which are required to remain within a specific threshold window. A configurable channel management block can be used to perform conversions in single, continuous, scan or discontinuous mode to support more advanced use.

To ensure a high accuracy on ADC, the ADC independent external reference voltage should be connected to VREFP/VREFN pins. According to the different packages, VREFP pin can be connected to VDDA pin, or external reference voltage, VREFN pin must be connected to VSSA pin. For packages without VREFP and VREFN pins, V\_REFP is internally connected to V\_DAA, and V\_REFN is internally connected to V\_SSA.

## 3.7. Digital to analog converter (DAC)

- ■ Two 12-bit DAC converter of independent output channel
- ■ 8-bit or 12-bit mode in conjunction with the DMA controller

The 12-bit buffered DAC channel is used to generate variable analog outputs. The DACs are designed with integrated resistor strings structure. The DAC channels can be triggered by the timer update outputs or EXTI with DMA support. The maximum output value of the DAC is V\_REFP

## 3.8. DMA

- ■ 16 channels DMA controller and each channel are configurable (8 for DMA0 and 8 for DMA1)
- ■ Support independent 8, 16, 32-bit memory and peripheral transfer
- ■ Peripherals supported: Timers, ADC, SPIs, I2Cs, USARTs, UARTs, DAC, I2S, SDIO and DCI

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p58_pic1.png)

Logo

GD32F405xx Datasheet

The flexible general-purpose DMA controllers provide a hardware method of transferring data between peripherals and/or memory without intervention from the CPU, thereby freeing up bandwidth for other system functions. Three types of access method are supported: peripheral to memory, memory to peripheral, memory to memory.

Each channel is connected to fixed hardware DMA requests. The priorities of DMA channel requests are determined by software configuration and hardware channel number. Transfer size of source and destination are independent and configurable.

## 3.9. General-purpose inputs/outputs (GPIOs)

- ■ Up to 114 fast GPIOs, all mappable on 16 external interrupt lines
- ■ Analog input/output configurable
- ■ Alternate function input/output configurable

There are up to 140 general purpose I0 pins (GPIO) in GD32F405xx, named PA0 ~ PA15, PB0 ~ PB15, PC0 ~ PC15, PD0 ~ PD15, PE0 ~ PE15, PF0 ~ PF15, PG0 ~ PG15 and PH0 ~ PH1 to implement logic input/output functions. Each of the GPIO ports has related control and configuration registers to satisfy the requirements of specific applications. The external interrupts on the GPIO pins of the device have related control and configuration registers in the Interrupt/event controller (EXTI). The GPIO ports are pin-shared with other alternative functions (AFs) to obtain maximum flexibility on the package pins. Each of the GPIO pins can be configured by software as output (push-pull or open-drain), as input (with or without pull-up or pull-down) or as peripheral alternate function. Most of the GPIO pins are shared with digital or analog alternate functions. All GPIOs are high-current capable except for analog inputs.

## 3.10. Timers and PWM generation

- ■ Two 16-bit advanced-control timer (TIMER0 &amp; TIMER7), eight 16-bit general timers (TIMER2, TIMER3, TIMER8 ~ TIMER13), two 32-bit general timers (TIMER1 &amp; TIMER4) and two 16-bit basic timer (TIMER5 &amp; TIMER6)
- ■ Up to 4 independent channels of PWM, output compare or input capture for each general timer and external trigger input
- ■ 16-bit, motor control PWM advanced-control timer with programmable dead-time generation for output match
- ■ Encoder interface controller with two inputs using quadrature decoder
- ■ 24-bit SysTick timer down counter
- ■ 2 watchdog timers (free watchdog timer and window watchdog timer)

The advanced-control timer (TIMER0 &amp; TIMER7) can be used as a three-phase PWM multiplexed on 6 channels. It has complementary PWM outputs with programmable dead-time generation. It can also be used as a complete general timer. The 4 independent channels can be used for input capture, output compare, PWM generation (edge- or center-aligned

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p59_pic1.png)

Logo

GD32F405xx Datasheet

counting modes) and single pulse mode output. If configured as a general 16-bit timer, it has the same functions as the TIMERx timer. It can be synchronized with external signals or to interconnect with other general timers together which have the same architecture and features.

The general timer, can be used for a variety of purposes including general time, input signal pulse width measurement or output waveform generation such as a single pulse generation or PWM output, up to 4 independent channels for input capture/output compare. TIMER1 &amp; TIMER4 is based on a 32-bit auto-reload up/downcounter and a 16-bit prescaler. TIMER2 &amp; TIMER3 is based on a 16-bit auto-reload up/downcounter and a 16-bit prescaler. TIMER8 ~ TIMER13 is based on a 16-bit auto-reload upcounter and a 16-bit prescaler. The general timer also supports an encoder interface with two inputs using quadrature decoder.

The basic timer, known as TIMER5 &amp; TIMER6, are mainly used for DAC trigger generation. They can also be used as a simple 16-bit time base.

The GD32F405xx have two watchdog peripherals, free watchdog timer and window watchdog timer. They offer a combination of high safety level, flexibility of use and timing accuracy.

The free watchdog timer includes a 12-bit down-counting counter and an 8-bit prescaler. It is clocked from an independent 32 KHz internal RC and as it operates independently of the main clock, it can operate in deep-sleep and standby modes. It can be used either as a watchdog to reset the device when a problem occurs, or as a free-running timer for application timeout management.

The window watchdog timer is based on a 7-bit down counter that can be set as free-running. It can be used as a watchdog to reset the device when a problem occurs. It is clocked from the main clock. It has an early wakeup interrupt capability and the counter can be frozen in debug mode.

The SysTick timer is dedicated for OS, but could also be used as a standard down counter. It features:

- ■ A 24-bit down counter
- ■ Auto reload capability
- ■ Maskable system interrupt generation when the counter reaches 0
- ■ Programmable clock source

## 3.11. Real time clock (RTC) and backup registers

- ■ Independent binary-coded decimal (BCD) format timer/counter with twenty 32-bit backup registers.
- ■ Calendar with sub-second, seconds, minutes, hours, week day, date, year and month automatically correction
- ■ Alarm function with wake up from deep-sleep and standby mode capability
- ■ On-the-fly correction for synchronization with master clock. Digital calibration with 1 ppm resolution for compensation of quartz crystal inaccuracy.

The real time clock is an independent timer which provides a set of continuously running

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p60_pic1.png)

Logo

GD32F405xx Datasheet

counters in backup registers to provide a real calendar function, and provides an alarm interrupt or an expected interrupt. It is not reset by a system or power reset, or when the device wakes up from standby mode. A prescaler is used for the time base clock and is by default configured to generate a time base of 1 second from a clock at 32.768 KHz from external crystal oscillator.

## 3.12. Inter-integrated circuit (I2C)

- ■ Up to three I2C bus interfaces can support both master and slave mode with a frequency up to 400 KHz (Fast mode)
- ■ Provide arbitration function, optional PEC (packet error checking) generation and checking
- ■ Supports 7-bit and 10-bit addressing mode and general call addressing mode

The I2C interface is an internal circuit allowing communication with an external I2C interface which is an industry standard two line serial interface used for connection to external hardware. These two serial lines are known as a serial data line (SDA) and a serial clock line (SCL). The I2C module provides two data transfer rates: 100 KHz of standard mode or 400 KHz of the fast mode. The I2C module also has an arbitration detect function to prevent the situation where more than one master attempts to transmit data to the I2C bus at the same time. A CRC-8 calculator is also provided in I2C interface to perform packet error checking for I2C data.

## 3.13. Serial peripheral interface (SPI)

- ■ Master or slave operation with full-duplex or simplex mode
- ■ Support both master and slave mode
- ■ Hardware CRC calculation and transmit automatic CRC error checking

The SPI interface uses 4 pins, among which are the serial data input and output lines (MISO &amp; MOSI), the clock line (SCK) and the slave select line (NSS). Both SPIs can be served by the DMA controller. The SPI interface may be used for a variety of purposes, including simplex synchronous transfers on two lines with a possible bidirectional data line or reliable communication using CRC checking.

## 3.14. Universal synchronous/asynchronous receiver transmitter (USART/UART)

- ■ Maximum speed up to 10.5MBit/s for USART0 and USART5
- ■ Maximum speed up to 5.25MBit/s for USART1, USART2, UART3 and UART4
- ■ Supports both asynchronous and clocked synchronous serial communication modes
- ■ IrDA SIR encoder and decoder support

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p61_pic1.png)

Logo

GD32F405xx Datasheet

■ LIN break generation and detection

■ ISO 7816-3 compliant smart card interface

The USART (USART0, USART1, USART2, USART5) and UART (UART3, UART4) are used to transfer data between parallel and serial interfaces, provides a flexible full duplex data exchange using synchronous or asynchronous transfer. It is also commonly used for RS-232 standard communication. The USART/UART includes a programmable baud rate generator which is capable of dividing the system clock to produce a dedicated clock for the USART/UART transmitter and receiver. The USART/UART also supports DMA function for high speed data communication.

## 3.15. Inter-IC sound (I2S)

■ Two I2S bus Interfaces with sampling frequency from 8 KHz to 192 KHz, multiplexed with SPI1 and SPI2

■ Support either master or slave mode Audio

■ Sampling frequencies from 8 KHz up to 192 KHz are supported

The Inter-IC sound (I2S) bus provides a standard communication interface for digital audio applications by 4-wire serial lines. GD32F405xx contain an I2S-bus interface that can be operated with 16/32 bit resolution in master or slave mode, pin multiplexed with SPI1 and SPI2. The audio sampling frequencies from 8 KHz to 192 KHz is supported.

## 3.16. Universal serial bus full-speed interface (USBFS)

■ One USB device/host/OTG full-speed Interface with frequency up to 12 Mbit/s

■ Internal 48 MHz oscillator support crystal-less operation

■ Internal main PLL for USB CLK compliantly

■ Internal USBFS PHY support

The Universal Serial Bus (USB) is a 4-wire bus with 4 bidirectional endpoints. The device controller enables 12 Mbit/s data exchange with integrated transceivers. Transaction formatting is performed by the hardware, including CRC generation and checking. It supports both host and device modes, as well as OTG mode with Host Negotiation Protocol (HNP) and Session Request Protocol (SRP). The controller contains a full-speed USB PHY internal. For full-speed or low-speed operation, no more external PHY chip is needed. It supports all the four types of transfer (control, bulk, Interrupt and isochronous) defined in USB 2.0 protocol. The required precise 48 MHz clock which can be generated from the internal main PLL (the clock source must use an HXTAL crystal oscillator) or by the internal 48 MHz oscillator in automatic trimming mode that allows crystal-less operation.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p62_pic1.png)

Logo

GD32F405xx Datasheet

## 3.17. Universal serial bus high-speed interface (USBHS)

■ One USB device/host/OTG high-speed Interface with frequency up to 480 Mbit/s

■ An external PHY device connected to the ULPI is required when using in HS mode

USBHS supports both host and device modes, as well as OTG mode with Host Negotiation Protocol (HNP) and Session Request Protocol (SRP). The controller provides ULPI interface for external USB PHY integration and it also contains a full-speed USB PHY internal. For full-speed or low-speed operation, no more external PHY chip is needed. It supports all the four types of transfer (control, bulk, Interrupt and isochronous) defined in USB 2.0 protocol. HUB connection is supported when USBHS operates at high-speed in host mode. There is also a DMA engine operating as an AHB bus master in USBHS to speed up the data transfer between USBHS and system.

## 3.18. Controller area network (CAN)

■ Two CAN2.0B interface with communication frequency up to 1 Mbit/s

■ Internal main PLL for CAN CLK compliantly

Controller area network (CAN) is a method for enabling serial communication in field bus. The CAN protocol has been used extensively in industrial automation and automotive applications. It can receive and transmit standard frames with 11-bit identifiers as well as extended frames with 29-bit identifiers. Each CAN has three mailboxes for transmission and two FIFOs of three message deep for reception. It also provides 28 scalable/configurable identifier filter banks for selecting the incoming messages needed and discarding the others.

## 3.19. Secure digital input and output card interface (SDIO)

■ Support SD2.0/SDIO2.0/MMC4.2 host interface

The Secure Digital Input and Output Card Interface (SDIO) provides access to external SD memory cards specifications version 2.0, SDIO card specification version 2.0 and multi-media card system specification version 4.2 with DMA supported. In addition, this interface is also compliant with CE-ATA digital protocol rev1.1.

## 3.20. Digital camera interface (DOI)

■ Digital video/picture capture

■ 8/10/12/14 data width supported

■ High transfer efficiency with DMA interface

■ Video/picture crop supported

■ Various pixel formats supported including JPEG/YCrCb/RGB

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p63_pic1.png)

Logo

GD32F405xx Datasheet

■ Hard/embedded synchronous signals supported

DCI is an 8-bit to 14-bit parallel interface that able to capture video or picture from a camera via Digital Camera Interface. It supports 8/10/12/14 bits data width through DMA operation.

## 3.21. Debug mode

■ Serial wire JTAG debug port (SWJ-DP)

The Arm ® SWJ-DP Interface is embedded and is a combined JTAG and serial wire debug port that enables either a serial wire debug or a JTAG probe to be connected to the target.

## 3.22. Package and operation temperature

■ BGA100 (GDF405VxH), LQFP144 (GD32F405Xz), LQFP100 (GD32F405Vx) and LQFP64 (GD32F405Rx)

■ Operation temperature range: -40°C to +85°C (industrial level)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p64_pic1.png)

Logo

## 4. Electrical characteristics

## 4.1. Absolute maximum ratings

The maximum ratings are the limits to which the device can be subjected without permanently damaging the device. Note that the device is not guaranteed to operate properly at the maximum ratings. Exposure to the absolute maximum rating conditions for extended periods may affect device reliability.

Table 4-1. Absolute maximum ratings (1)(4)

| Symbol     | Parameter                                   | Min        | Max        | Unit   |
|------------|---------------------------------------------|------------|------------|--------|
| VDD        | External voltage range (2)                  | VSS - 0.3  | VSS + 3.6  | V      |
| VDDA       | External analog supply voltage              | VSSA - 0.3 | VSSA + 3.6 | V      |
| VBAT       | External battery supply voltage             | VSS - 0.3  | VSS + 3.6  | V      |
| VIN        | Input voltage on 5V tolerant pin (3)        | VSS - 0.3  | VDD + 3.6  | V      |
| VIN        | Input voltage on other I/O                  | VSS - 0.3  | 3.6        | V      |
| [ΔVDDX]    | Variations between different VDD power pins | -          | 50         | mV     |
| [VSSX-VSS] | Variations between different ground pins    | -          | 50         | mV     |
| IIO        | Maximum current for GPIO pins               | -          | 25         | mA     |
| T A        | Operating temperature range                 | -40        | +85        | °C     |
| P D        | Power dissipation at T A = 85°C of LQFP144  | -          | 820        | mW     |
| P D        | Power dissipation at T A = 85°C of BGA100   | -          | 511        | mW     |
| P D        | Power dissipation at T A = 85°C of LQFP100  | -          | 697        | mW     |
| P D        | Power dissipation at T A = 85°C of LQFP64   | -          | 772        | mW     |
| T STG      | Storage temperature range                   | -65        | +150       | °C     |
| T J        | Maximum junction temperature                | -          | 125        | °C     |

(1) Guaranteed by design, not tested in production.

(2) All main power and ground pins should be connected to an external power source within the allowable range.

(3) V IN maximum value cannot exceed 5.5 V.

(4) It is recommended that V DD and V DDA are powered by the same source. The maximum difference between V DD and V DDA does not exceed 300 mV during power-up and operation.

## 4.2. Operating conditions characteristics

Table 4-2. DC operating conditions

| Symbol    | Parameter                                                       | Conditions    | Min (1)   | Typ   | Max (1)   | Unit   |
|-----------|-----------------------------------------------------------------|---------------|-----------|-------|-----------|--------|
| V DD      | Supply voltage                                                  | -             | 2.6       | 3.3   | 3.6       | V      |
| V DDA     | Analog supply voltage                                           | Same as V DD  | 2.6       | 3.3   | 3.6       | V      |
| V BAT (3) | Battery supply voltage                                          | -             | 1.8 (2)   | -     | 3.6       | V      |
| V Core    | Core logic supply voltage powered by internal voltage regulator | LDOVS[1:0]=01 | -         | 1.14  | -         | V      |
| V Core    | Core logic supply voltage powered by internal voltage regulator | LDOVS[1:0]=10 | -         | 1.26  | -         | V      |
| V Core    | Core logic supply voltage powered by internal voltage regulator | LDOVS[1:0]=11 | -         | 1.32  | -         | V      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p65_pic1.png)

Logo

- (1) Based on characterization, not tested in production.
- (2) In the application which VBAT supply the backup domains, if the VBAT voltage drops below the minimum value, when VDD is powered on again, it is necessary to refresh the registers of backup domains and enable LXTAL again.
- (3) When both VDD and VBAT are powered simultaneously, it is required that VBAT &lt;= VDD + 0.3 V.

## Figure 4-1. Recommended power supply decoupling capacitors (1) (2)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p65_pic2.png)

Electrical diagram

- (1) The VREFP and VREFN pins are only available on no less than 100-pin packages, or else the VREFP and VREFN pins are not available and internally connected to VDDA and VSSA pins. More details refer to AN056 GD32F4xx Hardware Development Guide.
- (2) All decoupling capacitors need to be as close as possible to the pins on the PCB board.

## Table 4-3. Clock frequency (1)

| Symbol   | Parameter            | Conditions   | Min   |   Max | Unit   |
|----------|----------------------|--------------|-------|-------|--------|
| f_HCLK   | AHB clock frequency  | -            | -     |   168 | MHz    |
| f_APB1   | APB1 clock frequency | -            | -     |    42 | MHz    |
| f_APB2   | APB2 clock frequency | -            | -     |    84 | MHz    |

- (1) Guaranteed by design, not tested in production.

## Table 4-4. Operating conditions at Power up / Power down (1)

| Symbol   | Parameter          | Conditions   |   Min | Max   | Unit   |
|----------|--------------------|--------------|-------|-------|--------|
| t_VDD    | VDD rise time rate | -            |     0 | ∞     | μs/ V  |
| t_VDD    | VDD fall time rate | -            |    20 | ∞     | μs/ V  |

- (1) Guaranteed by design, not tested in production.

## Table 4-5. Start-up timings of Operating conditions (1)(2)(3)

| Symbol     | Parameter     | Conditions                  |   Min |   Typ |   Max | Unit   |
|------------|---------------|-----------------------------|-------|-------|-------|--------|
| t_start-up | Start-up time | Code area in FLASH = 512 kB |   130 |   140 |   150 | ms     |

- (1) Guaranteed by design, not tested in production.
- (2) After power-up, the start-up time is the time between the rising edge of NRST high and the first I/O instruction conversion in SystemInit function.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p66_pic1.png)

Logo

(3) PLL is off.

Table 4-6. Power saving mode wakeup timings characteristics (1)

| Symbol        | Parameter                                           | Min   |   Typ | Max   | Unit   |
|---------------|-----------------------------------------------------|-------|-------|-------|--------|
| t Sleep (2)   | Wakeup from Sleep mode                              | -     |   1.5 | -     | μS     |
| t Sleep (2)   | Wakeup from Deep-sleep mode(LDO On)                 | -     |   3.3 | -     | μS     |
| t Sleep (2)   | Wakeup from Deep-sleep mode (LDO in low power mode) | -     |   3.3 | -     | μS     |
| t Standby (3) | Wakeup from Code area in FLASH = 512 Standby mode   | 130   |   140 | 150   | ms     |

(1) The wakeup time is measured from the wakeup event to the point at which the application code reads the first instruction under the below conditions: VDO = VDDA = 3.3 V, IRC16M = System clock = 16 MHz.

(2) Based on characterization, not tested in production.

(3) Guaranteed by design, not tested in production.

## 4.3. Power consumption

The power measurements specified in the tables represent that code with data executing from on-chip Flash with the following specifications.

Table 4-7. Power consumption characteristics (2)(3)(4)(5)(6)

| Symbol   | Parameter                 | Conditions                                                                             | Min   |   Typ (1) | Max   | Unit   |
|----------|---------------------------|----------------------------------------------------------------------------------------|-------|-----------|-------|--------|
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 168 MHz, All peripherals enabled  | -     |     83.00 | -     | mA     |
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 168 MHz, All peripherals disabled | -     |     50.90 | -     | mA     |
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 120 MHz, All peripherals enabled  | -     |     60.74 | -     | mA     |
|          | Supply current (Run mode) | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 120 MHz, All peripherals disabled | -     |     37.34 | -     | mA     |
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 108 MHz, All peripherals enabled  | -     |     55.36 | -     | mA     |
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 108 MHz, All peripherals disabled | -     |     34.76 | -     | mA     |
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 90 MHz, All peripherals enabled   | -     |     46.22 | -     | mA     |
|          |                           | V DD = V DDA = 3.3 V, HXTAL = 25 MHz, System clock = 90 MHz, All peripherals disabled  | -     |     29.52 | -     | mA     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p67_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol   | Parameter   | Conditions                                                                           | Min   |   Typ(1) | Max   | Unit   |
|----------|-------------|--------------------------------------------------------------------------------------|-------|----------|-------|--------|
|          |             | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 60 MHz, All peripherals enabled   | -     |    31.98 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 60 MHz, All peripherals disabled  | -     |    20.64 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 30 MHz, All peripherals enabled   | -     |    18.06 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 30 MHz, All peripherals disabled  | -     |    12.16 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 25 MHz, All peripherals enabled  | -     |     14.4 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 25 MHz, All peripherals disabled | -     |     9.48 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 16 MHz, All peripherals enabled  | -     |     10.1 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 16 MHz, All peripherals disabled | -     |     6.96 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 8 MHz, All peripherals enabled   | -     |     6.38 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 8 MHz, All peripherals disabled  | -     |     4.78 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 4 MHz, All peripherals enabled   | -     |     4.28 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 4 MHz, All peripherals disabled  | -     |      3.5 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 2 MHz, All peripherals enabled   | -     |      3.4 | -     | mA     |
|          |             | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 2 MHz, All peripherals disabled  | -     |     2.99 | -     | mA     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p68_pic1.png)

Logo

| Symbol                      | Parameter                                                                                           | Conditions   |   Min | Typ(1)   | Max   | Unit   |
|-----------------------------|-----------------------------------------------------------------------------------------------------|--------------|-------|----------|-------|--------|
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 168 MHz, CPU clock off, All peripherals enabled  | -            | 56.00 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 168 MHz, CPU clock off, All peripherals disabled | -            |  24.3 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 120 MHz, CPU clock off, All peripherals enabled  | -            | 41.64 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 120 MHz, CPU clock off, All peripherals disabled | -            | 18.72 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 108 MHz, CPU clock off, All peripherals enabled  | -            | 38.58 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 108 MHz, CPU clock off, All peripherals disabled | -            | 17.96 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 90 MHz, CPU clock off, All peripherals enabled   | -            | 31.94 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 90 MHz, CPU clock off, All peripherals disabled  | -            | 14.94 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 60 MHz, CPU clock off, All peripherals enabled   | -            | 22.48 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 60 MHz, CPU clock off, All peripherals disabled  | -            | 11.16 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 30 MHz, CPU clock off, All peripherals enabled   | -            | 13.34 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, HXTAL = 25 MHz, System clock = 30 MHz, CPU clock off, All peripherals disabled  | -            |  7.58 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 25 MHz, CPU clock off, All peripherals enabled  | -            | 10.52 | -        | mA    |        |
| Supply current (Sleep mode) | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 25 MHz, CPU clock off, All peripherals disabled | -            |   5.7 | -        | mA    |        |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p69_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol   | Parameter                        | Conditions                                                                                          | Min   |   Typ(1) | Max   | Unit   |
|----------|----------------------------------|-----------------------------------------------------------------------------------------------------|-------|----------|-------|--------|
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz,System clock = 16 MHz, CPU clock off, All peripherals enabled   | -     |     7.58 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 16 MHz, CPU clock off, All peripherals disabled | -     |     4.54 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 8 MHz, CPU clock off, All peripherals enabled   | -     |     5.18 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 8 MHz, CPU clock off, All peripherals disabled  | -     |     3.58 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 4 MHz, CPU clock off, All peripherals enabled   | -     |     3.78 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 4 MHz, CPU clock off, All peripherals disabled  | -     |        3 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 2 MHz, CPU clock off, All peripherals enabled   | -     |     3.14 | -     | mA     |
|          |                                  | VDD = VDDA = 3.3 V, IRC16M = 16 MHz, System clock = 2 MHz, CPU clock off, All peripherals disabled  | -     |     2.74 | -     | mA     |
|          | Supply current (Deep-Sleep mode) | VDD = VDDA = 3.3 V, LDO in normal power and normal driver mode, IRC32K off, RTC off                 | -     |     1.21 | 11    | mA     |
|          | Supply current (Deep-Sleep mode) | VDD = VDDA = 3.3 V, LDO in normal power and low driver mode, RTC off                                | -     |     1.18 | 11    | mA     |
|          | Supply current (Deep-Sleep mode) | VDD = VDDA = 3.3 V, LDO in low power and normal driver mode, IRC32K off, RTC off                    | -     |     0.83 | 11    | mA     |
|          | Supply current (Standby mode)    | VDD = VDDA = 3.3 V, LDO in low power and low driver mode, IRC32K off, RTC off                       | -     |      0.8 | 11    | mA     |
|          | Supply current (Standby mode)    | VDD = VDDA = 3.3 V, LXTAL off, IRC32K on, RTC on SRAM ON                                            | -     |     6.84 | 16.5  | μA     |
|          | Supply current (Standby mode)    | VDD = VDDA = 3.3 V, LXTAL off, IRC32K on, RTC off SRAM ON                                           | -     |      6.5 | 16.5  | μA     |
|          | Supply current (Standby mode)    | VDD = VDDA = 3.3 V, LXTAL off, IRC32K off, RTC off SRAM ON                                          | -     |     5.92 | 16.5  | μA     |
|          | Supply current (Standby mode)    | VDD = VDDA = 3.3 V, LXTAL off, IRC32K on, RTC on SRAM OFF                                           | -     |     5.22 | 16.5  | μA     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p70_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol   | Parameter                            | Conditions                                                                                            | Min   |   Typ(1) | Max   | Unit   |
|----------|--------------------------------------|-------------------------------------------------------------------------------------------------------|-------|----------|-------|--------|
|          |                                      | VDD = VDDA = 3.3 V, LXTAL off, IRC32K on, RTC off SRAM OFF                                            | -     |     4.87 | 16.5  | μA     |
|          |                                      | VDD = VDDA = 3.3 V, LXTAL off, IRC32K off, RTC off SRAM OFF                                           | -     |      4.3 | 16.5  | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.6 V, LXTAL on with external crystal, RTC on, LXTAL High driving SRAM ON   | -     |     3.84 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.3 V, LXTAL on with external crystal, RTC on, LXTAL High driving SRAM ON   | -     |     3.46 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 2.6 V, LXTAL on with external crystal, RTC on, LXTAL High driving SRAM ON   | -     |     3.26 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.6 V, LXTAL on with external crystal, RTC on, LXTAL High driving SRAM OFF  | -     |     1.99 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.3 V, LXTAL on with external crystal, RTC on, LXTAL High driving SRAM OFF  | -     |     1.82 | -     | μA     |
|          | Battery supply current (Backup mode) | VDD off, VDDA off, VBAT = 2.6 V, LXTAL on with external crystal, RTC on, LXTAL High driving, SRAM OFF | -     |     1.52 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.6 V, LXTAL on with external crystal, RTC on, LXTAL Low driving, SRAM ON   | -     |      3.2 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.3 V, LXTAL on with external crystal, RTC on, LXTAL Low driving, SRAM ON   | -     |      2.9 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 2.6 V, LXTAL on with external crystal, RTC on, LXTAL Low driving, SRAM ON   | -     |     2.65 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.6 V, LXTAL on with external crystal, RTC on, LXTAL Low driving, SRAM OFF  | -     |     1.36 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 3.3 V, LXTAL on with external crystal, RTC on, LXTAL Low driving, SRAM OFF  | -     |     1.25 | -     | μA     |
|          |                                      | VDD off, VDDA off, VBAT = 2.6 V, LXTAL on with external crystal, RTC on, LXTAL Low driving, SRAM OFF  | -     |     0.91 | -     | μA     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p71_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol   | Parameter   | Conditions                                                                         | Min   |   Typ(1) | Max   | Unit   |
|----------|-------------|------------------------------------------------------------------------------------|-------|----------|-------|--------|
|          |             | VDD off, VDD off, VBAT = 3.3 V, LXTAL off with external crystal, RTC off, SRAM ON  | -     |     1.82 | -     | μA     |
|          |             | VDD off, VDD off, VBAT = 2.6 V, LXTAL off with external crystal, RTC off, SRAM ON  | -     |     1.75 | -     | μA     |
|          |             | VDD off, VDD off, VBAT = 3.6 V, LXTAL off with external crystal, RTC off, SRAM OFF | -     |     0.13 | -     | μA     |
|          |             | VDD off, VDD off, VBAT = 3.3 V, LXTAL off with external crystal, RTC off, SRAM OFF | -     |     0.04 | -     | μA     |
|          |             | VDD off, VDD off, VBAT = 2.6 V, LXTAL off with external crystal, RTC off, SRAM OFF | -     |        0 | -     | μA     |

(1) Based on characterization, not tested in production.

(2) Unless otherwise specified, all values given for T A = 25 °C and test result is mean value.

(3) When System Clock is less than 4 MHz, an external source is used, and the HXTAL bypass function is needed, no PLL.

(4) When System Clock is greater than 8 MHz, a crystal 8 MHz is used, and the HXTAL bypass function is closed, using PLL.

(5) When analog peripheral blocks such as ADCs, DACs, HXTAL, LXTAL, IRC16M, or IRC32K are ON, an additional power consumption should be considered.

(6) All GPIOs are configured as analog mode except standby mode.

## Figure 4-2. Typical supply current consumption in Run mode

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p71_pic2.png)

Line chart

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p72_pic1.png)

Logo

Figure 4-3. Typical supply current consumption in Sleep mode

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p72_pic2.png)

Line chart

Table 4-8. Peripheral current consumption characteristics(1)

| Peripherals(5)   | Typical consumption at T A = 25 °C (TYP)   | Unit   |
|------------------|--------------------------------------------|--------|
| AHB1             | USB_ULPI + USB_HS                          | mA     |
| AHB1             | DMA1                                       | 2.79   |
| AHB1             | DMA0                                       | 2.82   |
| AHB1             | TCMSRAM                                    | 0.87   |
| AHB1             | BKPSRAM                                    | 0.77   |
| AHB1             | CRC                                        | 0.38   |
| AHB1             | GPIOA                                      | 0.48   |
| AHB1             | GPIOB                                      | 0.50   |
| AHB1             | GPIOC                                      | 0.48   |
| AHB1             | GPIOD                                      | 0.49   |
| AHB1             | GPIOE                                      | 0.51   |
| AHB1             | GPIOF                                      | 0.50   |
| AHB1             | GPIOG                                      | 0.50   |
| AHB1             | GPIOH                                      | 0.50   |
| AHB1             | GPIOI                                      | 0.48   |
| AHB2             | USB_FS                                     | 2.80   |
| AHB2             | TRNG                                       | 0.85   |
| AHB2             | DCI                                        | 1.05   |
| AHB3             | DAC1+DAC2(2)                               | 4.49   |

| APB1    | PMU          | 0.25      |
|---------|--------------|-----------|
| APB1    | CAN1         | 0.22      |
| APB1    | CAN0         | 0.25      |
| APB1    | I2C2         | 0.13      |
| APB1    | I2C1         | 0.14      |
| APB1    | I2C0         | 0.15      |
| APB1    | UART4        | 0.11      |
| APB1    | UART3        | 0.08      |
| APB1    | USART2       | 0.16      |
| APB1    | USART1       | 0.14      |
| APB1    | SPI2/I2S2(3) | 0.05/0.10 |
| APB1    | SPI1/I2S1(3) | 0.05/0.13 |
| APB1    | WWDG         | 0.77      |
| APB1    | TIMER13      | 0.77      |
| APB1    | TIMER12      | 0.85      |
| APB1    | TIMER11      | 0.86      |
| APB1    | TIMER6       | 0.66      |
| APB1    | TIMER5       | 0.65      |
| APB1    | TIMER4       | 1.05      |
| APB1    | TIMER3       | 0.97      |
| APB1    | TIMER2       | 0.96      |
| APB1    | TIMER1       | 1.04      |
| APB2    | SPI5         | 0.03      |
| APB2    | SPI4         | 0.03      |
| APB2    | TIMER10      | 0.54      |
| APB2    | TIMER9       | 0.53      |
| APB2    | TIMER8       | 0.58      |
| APB2    | SYSCFG       | 0.02      |
| APB2    | SPI3         | 0.05      |
| APB2    | SPI0         | 0.76      |
| APB2    | SDIO         | 1.26      |
| APB2    | ADC2(4)      | 1.06      |
| APB2    | ADC1(4)      | 1.08      |
| APB2    | ADC0(4)      | 1.41      |
| APB2    | USART5       | 0.98      |
| APB2    | USART0       | 0.89      |
| APB2    | TIMER7       | 1.87      |
| APB2    | TIMER0       | 1.84      |
| ADDAPB1 | IREF         | 0.36      |
| ADDAPB1 | CTC          | 0.78      |

(1) Based on characterization, not tested in production.

(2) DEN0 and DEN1 bits in the DAC\_CTL register are set to 1, and the converted value set to 0x800.

(3) Enable SPIx CLKEN, I2SSEL bit and I2SEN bit set to 1 in SPI\_I2SCTL.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p74_pic1.png)

Logo

(4) System clock = f\_HCLK = 168 MHz, f\_PB1 = f\_CLK/4, f\_PB2 = f\_HCLK/2, f\_ADCCCLK = f\_PB2/4, ADON bit is set to 1.

(5) If there is no other description, then V\_DO = V\_DDA = 3.3 V, HXTAL = 25 MHz, system clock = f\_HCLK = 168 MHz, f\_APB1 = f\_HCLK/4, f\_APB2 = f\_HCLK/2.

## 4.4. EMC characteristics

EMS (electromagnetic susceptibility) includes ESD (Electrostatic discharge, positive and negative) and FTB (Burst of Fast Transient voltage, positive and negative) testing result is given in Table 4-9. EMS characteristics, based on the EMS levels and classes compliant with IEC 61000 series standard.

Table 4-9. EMS characteristics (1)

| Symbol   | Parameter                                                                                                  | Conditions                                                                    | Level/Class   |
|----------|------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------|---------------|
| V_ESD    | Voltage applied to all device pins to induce a functional disturbance                                      | V_DD = 3.3 V, T_A = 25 °C LQFP144, f_HCLK = 168 MHz conforms to IEC 61000-4-2 | 3A            |
| V_FTB    | Fast transient voltage burst applied to induce a functional disturbance through 100 pF on VDD and VSS pins | V_DD = 3.3 V, T_A = 25 °C LQFP144, f_HCLK = 168 MHz conforms to IEC 61000-4-2 | 3A            |

(1) Based on characterization, not tested in production.

EMI (Electromagnetic Interference) emission test result is given in the Table 4-10. EMI characteristics (1), The electromagnetic field emitted by the device are monitored while an application, executing EEMBC code, is running. The test is compliant with SAE J1752-3:2017 standard which specifies the test board and the pin loading.

Table 4-10. EMI characteristics (1)

| Symbol   | Parameter   | Conditions                                                                         | Tested frequency band   |   Max vs. [f_HXTAL/f_HCLK] | Unit   |
|----------|-------------|------------------------------------------------------------------------------------|-------------------------|----------------------------|--------|
| SEM      | Peak level  | V_DD = 3.6 V, T_A = +25 °C, LQFP100, f_CLK = 168 MHz, conforms to SAE J1752-3:2017 | 0.15 MHz to 30 MHz      |                      -1.44 | dBμV   |
| SEM      | Peak level  | V_DD = 3.6 V, T_A = +25 °C, LQFP100, f_CLK = 168 MHz, conforms to SAE J1752-3:2017 | 30 MHz to 130 MHz       |                       3.05 | dBμV   |
| SEM      | Peak level  | V_DD = 3.6 V, T_A = +25 °C, LQFP100, f_CLK = 168 MHz, conforms to SAE J1752-3:2017 | 130 MHz to 1 GHz        |                      14.86 | dBμV   |

(1) Based on characterization, not tested in production.

## 4.5. Power supply supervisor characteristics

Table 4-11. Power supply supervisor characteristics

| Symbol   | Parameter                            | Conditions                                                                              | Min                          | Typ   | Max   | Unit   |
|----------|--------------------------------------|-----------------------------------------------------------------------------------------|------------------------------|-------|-------|--------|
| V_LVR(1) | Low voltage Detector level selection | LVDT<2:0> = 000(rising edge) LVDT<2:0> = 000(falling edge) LVDT<2:0> = 001(rising edge) | -                            | 2.15  | -     | V      |
| V_LVR(1) | Low voltage Detector level selection | LVDT<2:0> = 000(rising edge) LVDT<2:0> = 000(falling edge) LVDT<2:0> = 001(rising edge) | -                            | 2.04  | -     | V      |
| V_LVR(1) | Low voltage Detector level selection | LVDT<2:0> = 000(rising edge) LVDT<2:0> = 000(falling edge) LVDT<2:0> = 001(rising edge) | LVDT<2:0> = 001(rising edge) | -     | 2.28  | -      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p75_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol        | Parameter                  | Conditions                    | Min   |   Typ | Max   | Unit   |
|---------------|----------------------------|-------------------------------|-------|-------|-------|--------|
|               |                            | LVDT<2:0> = 001(falling edge) | -     |  2.17 | -     |        |
|               |                            | LVDT<2:0> = 010(rising edge)  | -     |  2.43 | -     |        |
|               |                            | LVDT<2:0> = 010(falling edge) | -     |  2.31 | -     |        |
|               |                            | LVDT<2:0> = 011(rising edge)  | -     |  2.56 | -     |        |
|               |                            | LVDT<2:0> = 011(falling edge) | -     |  2.45 | -     |        |
|               |                            | LVDT<2:0> = 100(rising edge)  | -     |   2.7 | -     |        |
|               |                            | LVDT<2:0> = 100(falling edge) | -     |  2.59 | -     |        |
|               |                            | LVDT<2:0> = 101(rising edge)  | -     |  2.84 | -     |        |
|               |                            | LVDT<2:0> = 101(falling edge) | -     |  2.73 | -     |        |
|               |                            | LVDT<2:0> = 110(rising edge)  | -     |  2.98 | -     |        |
|               |                            | LVDT<2:0> = 110(falling edge) | -     |  2.87 | -     |        |
|               |                            | LVDT<2:0> = 111(rising edge)  | -     |  3.12 | -     |        |
|               |                            | LVDT<2:0> = 111(falling edge) | -     |  3.01 | -     |        |
| V_LVDhys(2)   | LVD hystersis              | -                             | -     |   100 | -     | mV     |
| V_POR(1)      | Power on reset threshold   | -                             | -     |  2.40 | -     | V      |
| V_PDR(1)      | Power down reset threshold | -                             | -     |  1.80 | -     | V      |
| V_PDRhys(2)   | PDR hysteresis             | -                             | -     |   600 | -     | mV     |
| V_BOR3(2)     | Brownout level 3 threshold | Falling edge                  | -     |  2.79 | -     | V      |
|               |                            | Rising edge                   | -     |  2.88 | -     | V      |
| V_BOR2(2)     | Brownout level 2 threshold | Falling edge                  | -     |  2.49 | -     | V      |
|               |                            | Rising edge                   | -     |  2.58 | -     | V      |
| V_BOR1(2)     | Brownout level 1 threshold | Falling edge                  | -     |  2.19 | -     | V      |
|               |                            | Rising edge                   | -     |  2.29 | -     | V      |
| V_BORyst(2)   | BOR hysteresis             | -                             | -     |   100 | -     | mV     |
| t_RSTTEMPO(2) | Reset temporization        | -                             | -     |     2 | -     | ms     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p76_pic1.png)

Logo

## Figure 4-4. Recommended PDR\_ON pin circuit

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p76_pic2.png)

Electrical diagram

- (1) The PDR supervisor can be enabled/disabled through PDR\_ON pin.
- (2) When PDR\_ON pin is connected to VSS (Internal Reset OFF), the VBAT functionality is no more available and VBAT pin should be connected to VDD.
- (3) The PDR\_ON pin must be kept at high level. The user can flexibly adjust the value of the pull-up resistor R according to the specific scenario for a better performance.

## 4.6. Electrical sensitivity

The device is strained in order to determine its performance in terms of electrical sensitivity. Electrostatic discharges (ESD) are applied directly to the pins of the sample. Static latch-up (LU) test is based on the two measurement methods.

Table 4-12. ESD characteristics (1)

| Symbol    | Parameter                                             | Conditions              | Min   | Typ   |   Max | Unit   |
|-----------|-------------------------------------------------------|-------------------------|-------|-------|-------|--------|
| VESD(HBM) | Electrostatic discharge voltage (human body model)    | T A =25 °C; JS-001-2014 | -     | -     |  7000 | V      |
| VESD(CDM) | Electrostatic discharge voltage (charge device model) | T A =25 °C; JS-002-2014 | -     | -     |   800 | V      |

(1) Based on characterization, not tested in production.

Table 4-13. Static latch-up characteristics (1)

| Symbol   | Parameter             | Conditions         | Min   | Typ   | Max    | Unit   |
|----------|-----------------------|--------------------|-------|-------|--------|--------|
| LU       | I-test                | T A =25 °C; JESD78 | -     | -     | +/-200 | mA     |
| LU       | V supply over voltage | T A =25 °C; JESD78 | -     | -     | 5.4    | V      |

(1) Based on characterization, not tested in production.

## 4.7. External clock characteristics

Table 4-14. High speed external clock (HXTAL) generated from a crystal/ceramic

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p77_pic1.png)

Logo

## characteristics

| Symbol          | Parameter                                            | Conditions                               | Min   |   Typ | Max   | Unit   |
|-----------------|------------------------------------------------------|------------------------------------------|-------|-------|-------|--------|
| f_HXTAL (1)     | Crystal or ceramic frequency                         | 2.6 V <= V_DD <= 3.6 V                   | 4     |     8 | 32    | MHz    |
| R_E (2)         | Feedback resistor                                    | V_DD = 3.3 V                             | -     |   400 | -     | kΩ     |
| C_HXTAL (2) (3) | Recommended matching capacitance on OSCIN and OSCOUT | -                                        | -     |    20 | 30    | pF     |
| Ducy(HXTAL) (2) | Crystal or ceramic duty cycle                        | -                                        | 30    |    50 | 70    | %      |
| g_m (2)         | Oscillator transconductance                          | Startup                                  | -     |    25 | -     | mA/V   |
| I_DHDXTAL (1)   | Crystal or ceramic operating current                 | V_DD = 3.3 V, f_HXTAL = f_RC16M = 16 MHz | -     |     1 | -     | mA     |
| t_SUHXTAL (1)   | Crystal or ceramic startup time                      | V_DD = 3.3 V, f_HXTAL = f_RC16M = 16 MHz | -     |   1.8 | -     | ms     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

(3) C\_HXTAL1 = C\_HXTAL2 = 2*(CLOAD - Cs). For C\_HXTAL1 and C\_HXTAL2, it is recommended matching capacitance on OSCIN and OSCOUT. For C\_LOAD, it is crystal/ceramic load capacitance, provided by the crystal or ceramic manufacturer. For Cs, it is PCB and MCU pin stray capacitance.

Table 4-15. High speed external clock characteristics (HXTAL in bypass mode)

| Symbol           | Parameter                                     | Conditions             | Min      | Typ      | Max   | Unit   |
|------------------|-----------------------------------------------|------------------------|----------|----------|-------|--------|
| f_HXTAL_6x (1)   | External clock source or oscillator frequency | 2.6 V <= V_DD <= 3.6 V | 1        | -        | 50    | MHz    |
| V_HXTAL(2)       | OSCIN input pin high level voltage            | V_DD = 3.3 V           | 0.7 V_DD | -        | V_DD  | V      |
| V_HXTAL(2)       | OSCIN input pin low level voltage             | V_SS                   | -        | 0.3 V_DD | V     | ...    |
| t_HIL(HXTAL) (2) | OSCIN high or low time                        | -                      | 5        | -        | -     | ns     |
| t_RIF(HXTAL) (2) | OSCIN rise or fall time                       | -                      | -        | -        | 10    | ns     |
| C_IN (2)         | OSCIN input capacitance                       | -                      | -        | 5        | -     | pF     |
| Ducy(HXTAL) (2)  | Duty cycle                                    | -                      | 40       | -        | 60    | %      |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

Table 4-16. Low speed external clock (LXTAL) generated from a crystal/ceramic

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p78_pic1.png)

Logo

## characteristics

| Symbol            | Parameter                                                | Conditions                    | Min   | Typ    | Max   | Unit   |
|-------------------|----------------------------------------------------------|-------------------------------|-------|--------|-------|--------|
| f_LXTAL (1)       | Crystal or ceramic frequency                             | V_DD = 3.3 V                  | -     | 32.768 | -     | kHz    |
| C_LXTAL (2) (3)   | Recommended matching capacitance on OSC32IN and OSC32OUT | -                             | -     | 15     | -     | pF     |
| Ducy(LXTAL) (2)   | Crystal or ceramic duty cycle                            | -                             | 30    | -      | 70    | %      |
| g_m (2)           | Oscillator transconductance                              | Medium low driving capability | -     | 6      | -     | μA/V   |
| g_m (2)           | Oscillator transconductance                              | Higher driving capability     | -     | 18     | -     | μA/V   |
| I_DDLXT (1)       | Crystal or ceramic operating current                     | LXTALDRI = 0                  | -     | 0.9    | -     | μA     |
| I_DDLXT (1)       | Crystal or ceramic operating current                     | LXTALDRI = 1                  | -     | 1.5    | -     | μA     |
| t_SULXTAL (1) (4) | Crystal or ceramic startup time                          | -                             | -     | 1.8    | -     | s      |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

(3) C\_LXTAL1 = C\_LXTAL2 = 2*C\_LOAD - C\_S). For C\_LXTAL and C\_LXTAL2, it is recommended matching capacitance on OSC32IN and OSC32OUT. For C\_LOAD, it is crystal/ceramic load capacitance, provided by the crystal or ceramic manufacturer. For C\_S, it is PCB and MCU in stray capacitance.

(4) t\_SLXTAL is the startup time measured from the moment it is enabled (by software) to the 32.768 kHz oscillator stabilization flags is SET. This value varies significantly with the crystal manufacturer.

Table 4-17. Low speed external user clock characteristics (LXTAL in bypass mode)

| Symbol           | Parameter                                     | Conditions   | Min      | Typ    | Max      | Unit   |
|------------------|-----------------------------------------------|--------------|----------|--------|----------|--------|
| f_LXTAL_box (1)  | External clock source or oscillator frequency | V_DD = 3.3 V | -        | 32.768 | 1000     | kHz    |
| V_LXTAL (2)      | OSC32IN input pin high level voltage          | -            | 0.7 V_DD | -      | V_DD     | V      |
| V_LXTAL (2)      | OSC32IN input pin low level voltage           | -            | V_SS     | -      | 0.3 V_DD | V      |
| t_HLL(LXTAL) (2) | OSC32IN high or low time                      | -            | 450      | -      | -        | ns     |
| t_R/F(LXTAL) (2) | OSC32IN rise or fall time                     | -            | -        | -      | 50       | ns     |
| C_N (2)          | OSC32IN input capacitance                     | -            | -        | 5      | -        | pF     |
| Ducy(LXTAL) (2)  | Duty cycle                                    | -            | 30       | 50     | 70       | %      |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p79_pic1.png)

Logo

## 4.8. Internal clock characteristics

Table 4-18. High speed internal clock (IRC16M) characteristics

| Symbol        | Parameter                                                | Conditions                                       | Min   | Typ   | Max   | Unit   |
|---------------|----------------------------------------------------------|--------------------------------------------------|-------|-------|-------|--------|
| fIRC16M       | High Speed Internal Oscillator (IRC16M) frequency        | VDD = VDDA = 3.3 V                               | -     | 16    | -     | MHz    |
| ACIRC16M      | IRC16M oscillator Frequency accuracy, Factory-trimmed    | VDD = VDDA = 3.3 V, T A = -40 °C ~ +85 °C(1)     | -4.0  | -     | +5.0  | %      |
| ACIRC16M      | IRC16M oscillator Frequency accuracy, Factory-trimmed    | VDD = VDDA = 3.3 V, T A = 0 °C ~ +85 °C(1)       | -2.0  | -     | +2.0  | %      |
| ACIRC16M      | IRC16M oscillator Frequency accuracy, Factory-trimmed    | VDD = VDDA = 3.3 V, T A = 25 °C                  | -1.0  | -     | +1.0  | %      |
| ACIRC16M      | IRC16M oscillator Frequency accuracy, User trimming step | -                                                | -     | 0.5   | -     | %      |
| DUCYIRC16M(2) | IRC16M oscillator duty cycle                             | VDD = VDDA = 3.3 V                               | 45    | 50    | 55    | %      |
| IDDAIRC16M(1) | IRC16M oscillator operating current                      | VDD = VDDA = 3.3 V, fHCLK = fHXTAL_PLL = 168 MHz | -     | 66    | 80    | μA     |
| tTSURC16M(1)  | IRC16M oscillator startup time                           | VDD = VDDA = 3.3 V, fHCLK = fHXTAL_PLL = 168 MHz | -     | 2.5   | 4     | μS     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

Table 4-19. High speed internal clock (IRC48M) characteristics

| Symbol        | Parameter                                                | Conditions                                       | Min   | Typ   | Max   | Unit   |
|---------------|----------------------------------------------------------|--------------------------------------------------|-------|-------|-------|--------|
| fIRC48M       | High Speed Internal Oscillator (IRC48M) frequency        | VDD = 3.3 V                                      | -     | 48    | -     | MHz    |
| ACCIRC48M     | IRC48M oscillator Frequency accuracy, Factory-trimmed    | VDD = VDDA = 3.3 V, T A = -40 °C ~ +85 °C(1)     | -4.0  | -     | +5.0  | %      |
| ACCIRC48M     | IRC48M oscillator Frequency accuracy, Factory-trimmed    | VDD = VDDA = 3.3 V, T A = 0 °C ~ +85 °C(1)       | -3.0  | -     | +3.0  | %      |
| ACCIRC48M     | IRC48M oscillator Frequency accuracy, Factory-trimmed    | VDD = VDDA = 3.3 V, T A = 25 °C                  | -2.0  | -     | +2.0  | %      |
| ACCIRC48M     | IRC48M oscillator Frequency accuracy, User trimming step | -                                                | -     | 0.12  | -     | %      |
| DUCYIRC48M(2) | IRC48M oscillator duty cycle                             | VDD = VDDA = 3.3 V                               | 45    | 50    | 55    | %      |
| IDDAIRC48M(1) | IRC48M oscillator operating current                      | VDD = VDDA = 3.3 V, fHCLK = fHXTAL_PLL = 168 MHz | -     | 240   | 300   | μA     |
| tTSURC48M(1)  | IRC48M oscillator startup time                           | VDD = VDDA = 3.3 V, fHCLK = fHXTAL_PLL = 168 MHz | -     | 2.5   | 4     | μS     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p80_pic1.png)

Logo

- (1) Based on characterization, not tested in production.
- (2) Guaranteed by design, not tested in production.

Table 4-20. Low speed internal clock (IRC32K) characteristics

| Symbol             | Parameter                                        | Conditions                                                    | Min   |   Typ | Max   | Unit   |
|--------------------|--------------------------------------------------|---------------------------------------------------------------|-------|-------|-------|--------|
| f_{IRC32K}^{(1)}   | Low Speed Internal oscillator (IRC32K) frequency | V_{DD} = V_{DDA} = 3.3 V, T_{A} = -40 °C ~ +85 °C             | -     |    32 | -     | kHz    |
| I_{DDIRC32K}^{(2)} | IRC32K oscillator operating current              | V_{DD} = V_{DDA} = 3.3 V, f_{HCLK} = f_{HXTAL_PLL} = 168 MHz, | -     |   0.4 | 0.6   | μA     |
| t_{SUIRC32K}^{(2)} | IRC32K oscillator startup time                   | V_{DD} = V_{DDA} = 3.3 V, f_{HCLK} = f_{HXTAL_PLL} = 168 MHz, | -     |   110 | 150   | μs     |

- (1) Guaranteed by design, not tested in production.
- (2) Based on characterization, not tested in production.

## 4.9. PLL characteristics

Table 4-21. PLL characteristics

| Symbol           | Parameter                            | Conditions         | Min   | Typ   | Max   | Unit   |
|------------------|--------------------------------------|--------------------|-------|-------|-------|--------|
| f_{PLLIN}^{(1)}  | PLL input clock frequency            | -                  | 1     | -     | 4     | MHz    |
| f_{PLLOUT}^{(2)} | PLL output clock frequency           | -                  | 32    | -     | 250   | MHz    |
| f_{VCO}^{(2)}    | PLL VCO output clock frequency       | -                  | 64    | -     | 500   | MHz    |
| t_{LOCK}^{(2)}   | PLL lock time                        | VCO freq = 100 MHz | -     | 80    | 168   | μs     |
| t_{LOCK}^{(2)}   | PLL lock time                        | VCO freq = 500 MHz | -     | 100   | 300   | μs     |
| I_{DDA}^{(1)/3}  | Current consumption on V_{DDA}       | VCO freq = 500 MHz | -     | 1100  | -     | μA     |
| JitterPLL        | Cycle to cycle Jitter(rms)           | System clock       | -     | 40    | -     | ps     |
| JitterPLL        | Cycle to cycle Jitter (peak to peak) | System clock       | -     | 400   | -     | ps     |

- (1) Based on characterization, not tested in production.
- (2) Guaranteed by design, not tested in production.
- (3) System clock = IRC16M = 16 MHz, PLL clock source = IRC16M/2 = 8 MHz, f\_{ELOUT} = 168 MHz.
- (4) Value given with main PLL running.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p81_pic1.png)

Logo

## GD32F405xx Datasheet

## Table 4-22. PLLI2S characteristics

| Symbol       | Parameter                            | Conditions         | Min   | Typ   | Max   | Unit   |
|--------------|--------------------------------------|--------------------|-------|-------|-------|--------|
| f PLIN (1)   | PLLI2S input clock frequency         | -                  | 1     | -     | 4     | MHz    |
| f PLOUT (2)  | PLLI2S output clock frequency        | -                  | 32    | -     | 250   | MHz    |
| f VCO (2)    | PLLI2S VCO output clock frequency    | -                  | 64    | -     | 500   | MHz    |
| t LLOCK (2)  | PLLI2S lock time                     | VCO freq = 100 MHz | -     | 80    | 168   | μs     |
| t LLOCK (2)  | PLLI2S lock time                     | VCO freq = 500 MHz | -     | 100   | 300   | μs     |
| l DDA (1)(3) | Current consumption on V DDA         | VCO freq = 500 MHz | -     | 1100  | -     | μA     |
| l DDA (1)(3) | Cycle to cycle jitter(rms)           | System clock       |       | 40    | -     |        |
| Jitter PLL   | Cycle to cycle Jitter (peak to peak) | System clock       | -     | 400   | -     | ps     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

(3) System clock = IRC16M = 16 MHz, PLL clock source = IRC16M/2 = 8 MHz, f PLLOUT = 168 MHz.

(4) Value given with main PLLI2S running.

## Table 4-23. PLLSAI characteristics

| Symbol       | Parameter                            | Conditions         | Min   | Typ   | Max   | Unit   |
|--------------|--------------------------------------|--------------------|-------|-------|-------|--------|
| f PLIN (1)   | PLLSAI input clock frequency         | -                  | 1     | -     | 4     | MHz    |
| f PLLOUT (2) | PLLSAI output clock frequency        | -                  | 32    | -     | 250   | MHz    |
| f VCO (2)    | PLLSAI VCO output clock frequency    | -                  | 64    | -     | 500   | MHz    |
| t LLOCK (2)  | PLLSAI lock time                     | VCO freq = 100 MHz | -     | 80    | 168   | μs     |
| t LLOCK (2)  | PLLSAI lock time                     | VCO freq = 500 MHz | -     | 100   | 300   | μs     |
| l DDA (1)(3) | Current consumption on V DDA         | VCO freq = 500 MHz | -     | 1100  | -     | μA     |
| Jitter PLL   | Cycle to cycle Jitter(rms)           | System clock       | -     | 40    | -     | ps     |
| Jitter PLL   | Cycle to cycle Jitter (peak to peak) | System clock       | -     | 400   | -     | ps     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

(3) System clock = IRC16M = 16 MHz, PLL clock source = IRC16M/2 = 8 MHz, f PLLOUT = 168 MHz.

(4) Value given with main PLLSAI running.

## Table 4-24. PLL spread spectrum clock generation (SSCG) characteristics

| Symbol   | Parameter                 | Conditions   | Min   | Typ   | Max     | Unit   |
|----------|---------------------------|--------------|-------|-------|---------|--------|
| f mod    | Modulation frequency      | -            | -     | -     | 10      | KHz    |
| mdamp    | Peak modulation amplitude | -            | -     | -     | 2       | %      |
| MODCNT*  | -                         | -            | -     | -     | 2 15 -1 | -      |
| MODSTEP  |                           |              |       |       |         |        |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p82_pic1.png)

Logo

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

Equation 1: SSCG configuration equation:

MODCNT = round(fPLIN/4/mod)

MODSTEP = round(mdamp ∗ PLLN ∗ 2 14 / (MODCNT ∗ 100))

The formula above (Equation 1) is SSCG configuration equation.

## 4.10. Memory characteristics

Table 4-25. Flash memory characteristics (1)

| Symbol         | Parameter                                                            | Conditions                    | Min   | Typ   | Max   | Unit    |
|----------------|----------------------------------------------------------------------|-------------------------------|-------|-------|-------|---------|
| PECYC          | Number of guaranteed program erase cycles before failure (Endurance) | T A = -40 °C ~ +85 °C         | 100   | -     | -     | kcycles |
| t READ         | Read time at code flash area                                         | -                             | 1     | -     | hclks |         |
| t READ         | Read time at data flash area                                         | 52                            | -     | 4172  |       |         |
| t RET          | Data retention time                                                  | T A =70°C after up to 0 cycle | -     | 20    | -     | years   |
| t PROG         | Word programming time                                                | T A = -40°C ~ +85 °C          | -     | 37.5  | 180   | μs      |
| t EERASE16KB   | Sector(16kB) erase time                                              | T A = -40°C ~ +85 °C          | -     | 200   | 2000  | ms      |
| t EERASE64kB   | Sector(64kB) erase time                                              | T A = -40°C ~ +85 °C          | -     | 300   | 4000  | ms      |
| t EERASE128KB  | Sector(128kB) erase time                                             | T A = -40°C ~ +85 °C          | -     | 600   | 8000  | ms      |
| t MERASE(512K) | Mass erase time                                                      | T A = -40°C ~ +85 °C          | -     | 2.4   | 32    | s       |
| t MERASE(1MB)  | Mass erase time                                                      | T A = -40°C ~ +85 °C          | -     | 4.8   | 64    | s       |
| t MERASE(2MB)  | Mass erase time                                                      | T A = -40°C ~ +85 °C          | -     | 9.6   | 128   | s       |
| t MERASE(3MB)  | Mass erase time                                                      | T A = -40°C ~ +85 °C          | -     | 14.4  | 192   | s       |

(1) Guaranteed by design and/or characterization, not 100% tested in production.

## 4.11. NRST pin characteristics

Table 4-26. NRST pin characteristics

| Symbol         | Parameter                          | Conditions           | Min      | Typ   | Max        | Unit   |
|----------------|------------------------------------|----------------------|----------|-------|------------|--------|
| V IL(NRST) (1) | NRST Input low level voltage       | V DD = V DDA = 2.6 V | -0.3     | -     | 0.3 V DD   | V      |
| V IH(NRST) (1) | NRST Input high level voltage      | V DD = V DDA = 2.6 V | 0.7 V DD | -     | V DD + 0.3 | V      |
| V hyst (1)     | Schmidt trigger Voltage hysteresis | -                    | 360      | -     | mV         |        |
| V IL(NRST) (1) | NRST Input low level voltage       | V DD = V DDA = 3.3 V | -0.3     | -     | 0.3 V DD   | V      |
| V IH(NRST) (1) | NRST Input high level voltage      | V DD = V DDA = 3.3 V | 0.7 V DD | -     | V DD + 0.3 | V      |
| V hyst (1)     | Schmidt trigger Voltage hysteresis | -                    | 420      | -     | mV         |        |
| V IL(NRST) (1) | NRST Input low level voltage       | V DD = V DDA = 3.6 V | -0.3     | -     | 0.3 V DD   | V      |
| V IH(NRST) (1) | NRST Input high level voltage      | V DD = V DDA = 3.6 V | 0.7 V DD | -     | V DD + 0.3 | V      |
| V hyst (1)     | Schmidt trigger Voltage hysteresis | -                    | 440      | -     | mV         |        |
| R buf (2)      | Pull-up equivalent resistor        | -                    | -        | 40    | -          | kΩ     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p83_pic1.png)

Logo

Figure 4-5. Recommended external NRST pin circuit(1)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p83_pic2.png)

Electrical diagram

(1) Unless the voltage on NRST pin go below V IL(NRST) level, the device would not generate a reliable reset.

## 4.12. GPIO characteristics

Table 4-27. I/O port DC characteristics (1)(3)

| Symbol   | Parameter                                              | Conditions                     | Min      | Typ   | Max      | Unit   |
|----------|--------------------------------------------------------|--------------------------------|----------|-------|----------|--------|
| V IL     | Standard IO Low level input voltage                    | 2.6 V <= V DD = V DDA <= 3.6 V | -        | -     | 0.3 V DD | V      |
| V IL     | 5V-tolerant IO Low level input voltage                 | 2.6 V <= V DD = V DDA <= 3.6 V | -        | -     | 0.3 V DD | V      |
| V IH     | Standard IO High level input voltage                   | 2.6 V <= V DD = V DDA <= 3.6 V | 0.7 V DD | -     | -        | V      |
| V IH     | 5V-tolerant IO High level input voltage                | 2.6 V <= V DD = V DDA <= 3.6 V | 0.7 V DD | -     | -        | V      |
| V OL     | Low level output voltage for an IO Pin (IIO = +8 mA)   | V DD = 2.6 V                   | -        | -     | 0.2      | V      |
| V OL     | Low level output voltage for an IO Pin (IIO = +8 mA)   | V DD = 3.3 V                   | -        | -     | 0.2      | V      |
| V OL     | Low level output voltage for an IO Pin (IIO = +20 mA)  | V DD = 3.6 V                   | -        | -     | 0.46     | V      |
| V OL     | Low level output voltage for an IO Pin (IIO = +20 mA)  | V DD = 3.3 V                   | -        | -     | 0.40     | V      |
| V OL     | Low level output voltage for an IO Pin (IIO = +20 mA)  | V DD = 3.6 V                   | -        | -     | 0.40     | V      |
| V OH     | High level output voltage for an IO Pin (IIO = +8 mA)  | V DD = 2.6 V                   | 2.38     | -     | -        | V      |
| V OH     | High level output voltage for an IO Pin (IIO = +8 mA)  | V DD = 3.3 V                   | 3.1      | -     | -        | V      |
| V OH     | High level output voltage for an IO Pin (IIO = +8 mA)  | V DD = 3.6 V                   | 3.4      | -     | -        | V      |
| V OH     | High level output voltage for an IO Pin (IIO = +20 mA) | V DD = 2.6 V                   | 2.05     | -     | -        | V      |
| V OH     | High level output voltage for an IO Pin (IIO = +20 mA) | V DD = 3.3 V                   | 2.84     | -     | -        | V      |
| V OH     | High level output voltage for an IO Pin (IIO = +20 mA) | V DD = 3.6 V                   | 3.12     | -     | -        | V      |
| R PL(2)  | Internal pull-up resistor                              | V IN = V SS                    | 30       | 40    | 50       | kΩ     |
| R PL(2)  | Internal pull-up resistor                              | -                              | 7.5      | 10    | 13.5     | kΩ     |
| R PP(2)  | Internal pull-                                         | V IN = V DD                    | 30       | 40    | 50       | kΩ     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p84_pic1.png)

Logo

|    | down resistor   | PA10   | -   | 7.5   | 10   | 13.5   |    |
|----|-----------------|--------|-----|-------|------|--------|----|

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

(3) All pins except PC13 / PC14 / PC15 / PI8. Since PC13 to PC15 and PI8 are supplied through the Power Switch, which can only be obtained by a small current (typical source capability:3mA shared between these IOs, but sink capability is same as other IO), the speed of GPIOs PC13 to PC15 and PI8 should not exceed 2 MHz when they are in output mode(maximum load: 30 pF).

Table 4-28. I/O port AC characteristics (1)(2)

| GPIOx_OSPD[1:0] bit value (3)   | Parameter                                         | Conditions                        | Max                               |   Unit |     |
|---------------------------------|---------------------------------------------------|-----------------------------------|-----------------------------------|--------|-----|
| GPIOx_OSPD0->OSPDy[1:0] = 00    | Maximum frequency (4)                             | 2.6 <= V_DD <= 3.6 V, C_L = 10 pF | 30                                |     25 |     |
| GPIOx_OSPD0->OSPDy[1:0] = 00    | Maximum frequency (4)                             | 2.6 <= V_DD <= 3.6 V, C_L = 30 pF | 30                                |     25 |     |
| GPIOx_OSPD0->OSPDy[1:0] = 00    | GPIOx_OSPD0->OSPDy[1:0] = 01                      | Maximum frequency (4)             | 2.6 <= V_DD <= 3.6 V, C_L = 50 pF |     15 |  80 |
| GPIOx_OSPD0->OSPDy[1:0] = 00    | GPIOx_OSPD0->OSPDy[1:0] = 01 (IO_Speed = 25 MHz)  | Maximum frequency (4)             | 2.6 <= V_DD <= 3.6 V, C_L = 10 pF |     95 |  20 |
| GPIOx_OSPD0->OSPDy[1:0] = 00    | GPIOx_OSPD0->OSPDy[1:0] = 10 (IO_Speed = 50 MHz)  | Maximum frequency (4)             | 2.6 <= V_DD <= 3.6 V, C_L = 30 pF |     80 |  50 |
| GPIOx_OSPD0->OSPDy[1:0] = 00    | GPIOx_OSPD0->OSPDy[1:0] = 11 (IO_Speed = 200 MHz) | Maximum frequency (4)             | 2.6 <= V_DD <= 3.6 V, C_L = 10 pF |    200 | 170 |
| GPIOx_OSPD0->OSPDy[1:0] = 00    | GPIOx_OSPD0->OSPDy[1:0] = 11 (IO_Speed = 200 MHz) | Maximum frequency (4)             | 2.6 <= V_DD <= 3.6 V, C_L = 30 pF |    200 | 170 |
| GPIOx_OSPD0->OSPDy[1:0] = 00    |                                                   |                                   | 2.6 <= V_DD <= 3.6 V, C_L = 50 pF |    130 |     |

(1) Based on characterization, not tested in production.

(2) Unless otherwise specified, all test results given for T A = 25 °C.

(3) The I/O speed is configured using the GPIOx\_OSPD -&gt;OSPDy[1:0] bits. Refer to the GD32F4xx user manual which is selected to set the GPIO port output speed.

(4) The maximum frequency is defined in Figure 4-6, and maximum frequency cannot exceed 168 MHz.

Figure 4-6. I/O port AC characteristics definition

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p85_pic1.png)

Logo

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p85_pic2.png)

Line chart

## 4.13. ADC characteristics

Table 4-29. ADC characteristics

| Symbol      | Parameter                                       | Conditions                      | Min   | Typ   | Max   | Unit   |
|-------------|-------------------------------------------------|---------------------------------|-------|-------|-------|--------|
| VDDA(1)     | Operating voltage                               | -                               | 2.6   | 3.3   | 3.6   | V      |
| VN(1)       | ADC input voltage range                         | -                               | 0     | -     | VREFP | V      |
| VREFP(2)(3) | Positive Reference Voltage                      | -                               | 2.6   | -     | VDDA  | V      |
| VREFN(2)    | Negative Reference Voltage                      | -                               | -     | VSSA  | -     | V      |
| fADC(1)     | ADC clock                                       | -                               | 0.1   | -     | 40    | MHz    |
| fS(1)       | Sampling rate                                   | 12-bit                          | 0.007 | -     | 2.6   | MS     |
| fS(1)       | Sampling rate                                   | 10-bit                          | 0.008 | -     | 3.1   | PS     |
| fS(1)       | Sampling rate                                   | 8-bit                           | 0.01  | -     | 3.6   | PS     |
| fS(1)       | Sampling rate                                   | 6-bit                           | 0.011 | -     | 4.4   |        |
| VAN(1)      | Analog input voltage                            | 16 external;3 internal          | 0     | -     | VDDA  | V      |
| RAN(2)      | External input impedance                        | See Equation 2                  | -     | -     | 52.1  | kΩ     |
| RADC(2)     | Input sampling switch resistance                | -                               | -     | -     | 0.55  | kΩ     |
| CADC(2)     | Input sampling capacitance                      | No pin/pad capacitance included | -     | -     | 5.5   | pF     |
| tCIO(2)     | Calibration time                                | fADC = 40 MHz                   | -     | 3.275 | -     | μs     |
| tS(2)       | Sampling time                                   | fADC = 40 MHz                   | 0.075 | -     | 12    | μs     |
| tCONV(2)    | Total conversion time (including sampling time) | 12-bit                          | -     | 15    | -     | 1/     |
| tCONV(2)    | Total conversion time (including sampling time) | 10-bit                          | -     | 13    | -     | fADC   |
| tCONV(2)    | Total conversion time (including sampling time) | 8-bit                           | -     | 11    | -     | fADC   |
| tCONV(2)    | Total conversion time (including sampling time) | 6-bit                           | -     | 9     | -     | fADC   |
| tSU(2)      | Startup time                                    | -                               | -     | -     | 1     | μs     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

(3) VREFP should always be equal to or less than VDDA, especially during power up.

$$Equation 2:\text{RAINmaxformula}R_{AIN}<\frac{T_{s}}{f_{ADC}C_{ADC}^{s\text{In}}(2N+2)}-R_{ADC}$$

The formula above (Equation 2) is used to determine the maximum external impedance allowed for an error below 1/4 of LSB. Here N = 12 (from 12-bit resolution).

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p86_pic1.png)

Logo

## Table 4-30. ADC RAIN max for f ADC = 40 MHz (2)

|   T s (cycles) |   t s (us) | R AIN max (KΩ)   |
|----------------|------------|------------------|
|              3 |      0.075 | 0.85             |
|             15 |      0.375 | 6.5              |
|             28 |        0.7 | 12.6             |
|             55 |      1.375 | 25.2             |
|             84 |        2.1 | 38.8             |
|            112 |        2.8 | 51.9             |
|            144 |        3.6 | N/A              |
|            480 |         12 | N/A              |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

## Table 4-31. ADC dynamic accuracy at f ADC = 30 MHz (1)

| Symbol   | Parameter                            | Test conditions           |   Min |   Typ | Max   | Unit   |
|----------|--------------------------------------|---------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | f ADC = 30 MHz            |  10.5 |  10.6 | -     | bits   |
| SNDR     | Signal-to-noise and distortion ratio | V DDA = V REFP = 2.6 V    |    65 |  65.6 | -     | dB     |
| SNR      | Signal-to-noise ratio                | Input Frequency = 110 kHz |  65.5 |    66 | -     | dB     |
| THD      | Total harmonic distortion            | Temperature = 25 °C       |   -74 |   -76 | -     | dB     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

## Table 4-32. ADC dynamic accuracy at f ADC = 30 MHz (1)

| Symbol   | Parameter                            | Test conditions           |   Min |   Typ | Max   | Unit   |
|----------|--------------------------------------|---------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | f ADC = 30 MHz            |  10.7 |  10.8 | -     | bits   |
| SNDR     | Signal-to-noise and distortion ratio | V DDA = V REFP = 3.3 V    |  66.2 |  65.8 | -     | dB     |
| SNR      | Signal-to-noise ratio                | Input Frequency = 110 kHz |  66.8 |  67.4 | -     | dB     |
| THD      | Total harmonic distortion            | Temperature = 25 °C       |   -71 |   -75 | -     | dB     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

## Table 4-33. ADC dynamic accuracy at f ADC = 36 MHz (1)

| Symbol   | Parameter                            | Test conditions           |   Min |   Typ | Max   | Unit   |
|----------|--------------------------------------|---------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | f ADC = 36 MHz            |  10.3 |  10.4 | -     | bits   |
| SNDR     | Signal-to-noise and distortion ratio | V DDA = V REFP = 3.3 V    |  63.8 |  64.4 | -     | dB     |
| SNR      | Signal-to-noise ratio                | Input Frequency = 110 kHz |  64.2 |    65 | -     | dB     |
| THD      | Total harmonic distortion            | Temperature = 25 °C       |   -70 |   -72 | -     | dB     |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

## Table 4-34. ADC dynamic accuracy at f ADC = 40 MHz (1)

| Symbol   | Parameter                            | Test conditions        |   Min |   Typ | Max   | Unit   |
|----------|--------------------------------------|------------------------|-------|-------|-------|--------|
| ENOB     | Effective number of bits             | f ADC = 40 MHz         |   9.9 |  10.0 | -     | bits   |
| SNDR     | Signal-to-noise and distortion ratio | V DDA = V REFP = 3.3 V |  61.4 |    62 | -     | dB     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p87_pic1.png)

Logo

## GD32F405xx Datasheet

| SNR   | Signal-to-noise ratio     | Input Frequency = 110   |   62 |   62.4 | -   |
|-------|---------------------------|-------------------------|------|--------|-----|
| THD   | Total harmonic distortion | kHz                     |  -68 |    -70 | -   |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

Table 4-35. ADC static accuracy at $f_{ADC}$ = 15 MHz (1)

| Symbol   | Parameter                    | Test conditions                | Typ    | Max    | Unit   |
|----------|------------------------------|--------------------------------|--------|--------|--------|
| Offset   | Offset error                 | $f_{ADC}$ = 15 MHz             | +/-2   | +/-3   | LSB    |
| DNL      | Differential linearity error | $V_{DDA}$ = $V_{REFP}$ = 3.3 V | +/-0.9 | +/-1.2 | LSB    |
| INL      | Integral linearity error     | $V_{DDA}$ = $V_{REFP}$ = 3.3 V | +/-1.1 | +/-1.5 | LSB    |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

## 4.14. Temperature sensor characteristics

Table 4-36. Temperature sensor characteristics (1)

| Symbol                  | Parameter                                      | Min   | Typ    | Max   | Unit   |
|-------------------------|------------------------------------------------|-------|--------|-------|--------|
| $$T_{L}$$               | VSENSE linearity with temperature              | -     | +/-1.5 | -     | °C     |
| Avg_Slope               | Average slope                                  | -     | 4.1    | -     | mV/°C  |
| $$V_{25}$$              | Voltage at 25 °C                               | -     | 1.45   | -     | V      |
| $$t_{s\text{temp}}(2)$$ | ADC sampling time when reading the temperature | -     | 17.1   | -     | μs     |

(1) Based on characterization, not tested in production.

(2) Shortest sampling time can be determined in the application by multiple iterations.

## 4.15. DAC characteristics

Table 4-37. DAC characteristics

| Symbol          | Parameter                  | Conditions                            | Min   | Typ         | Max         | Unit   |
|-----------------|----------------------------|---------------------------------------|-------|-------------|-------------|--------|
| $$V_{DDA}(1)$$  | Operating voltage          | -                                     | 2.6   | 3.3         | 3.6         | V      |
| $$V_{REFP}(2)$$ | Positive Reference Voltage | -                                     | 2.6   | -           | $$V_{DDA}$$ | V      |
| $$V_{REFN}(2)$$ | Negative Reference Voltage | -                                     | -     | $$V_{SSA}$$ | -           | V      |
| $$R_{LOAD}(2)$$ | Resistive load             | Resistive load with buffer ON         | 5     | -           | -           | kΩ     |
| $$R(2)$$        | Impedance output           | Impedance output with buffer OFF      | -     | -           | 15          | kΩ     |
| $$C_{LOAD}(2)$$ | Capacitive load            | Capacitive load with buffer ON        | -     | -           | 50          | pF     |
| $$DAC_{OUT}$$   | Lower DAC_OUT voltage      | Lower DAC_OUT voltage with buffer ON  | 0.2   | -           | -           | V      |
| $$DAC_{OUT}$$   | Lower DAC_OUT voltage      | Lower DAC_OUT voltage with buffer OFF | 0.5   | -           | -           | mV     |
| $$DAC_{OUT}$$   | Higher DAC_OUT voltage     | Higher DAC_OUT voltage with buffer ON | -     | -           | $$V_{DDA}$$ | V      |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p88_pic1.png)

Logo

## GD32F405xx Datasheet

|                 |                                                                    | Higher DAC_OUT voltage with buffer OFF                        | -   | -      | V DDA - 1LSB   | V    |
|-----------------|--------------------------------------------------------------------|---------------------------------------------------------------|-----|--------|----------------|------|
| I DDA (1)       | DAC current consumption in quiescent mode                          | With no load, middle code(0x800) on the input, V REFP = 3.6 V | -   | -      | 500            | μA   |
| I DDA (1)       | DAC current consumption in quiescent mode                          | With no load, worst code(0xF1C) on the input, V REFP = 3.6 V  | -   | -      | 560            | μA   |
| I DDRVREF (1)   | DAC current consumption in quiescent mode                          | With no load, middle code(0x800) on the input, V REFP = 3.6 V | -   | 86     | -              | μA   |
| I DDRVREF (1)   | DAC current consumption in quiescent mode                          | With no load, worst code(0xF1C) on the input, V REFP = 3.6 V  | -   | 298    | -              | μA   |
| DNL (1)         | Differential non linearity                                         | 10-bit configuration                                          | -   | -      | +/-0.5         | LSB  |
| DNL (1)         | Differential non linearity                                         | 12-bit configuration                                          | -   | -      | +/-2           |      |
| INL (1)         | Integral non linearity                                             | 10-bit configuration                                          | -   | -      | +/-1           | LSB  |
| INL (1)         | Integral non linearity                                             | 12-bit configuration                                          | -   | -      | +/-4           |      |
| Offset (1)      | Offset error                                                       | DAC in 12-bit mode                                            | -   | -      | +/-12          | LSB  |
| GE (1)          | Gain error                                                         | DAC in 12-bit mode                                            | -   | +/-0.5 | -              | %    |
| T setting (1)   | Settling time                                                      | C LOAD <= 50 pF, R LOAD >= 5 kΩ                               | -   | 0.5    | 1              | μs   |
| T wakeup (2)    | Wakeup from off state                                              | -                                                             | -   | 5      | 10             | μs   |
| Update rate (2) | Max frequency for a correct DAC_OUT change from code i to i+/-1LSB | C LOAD <= 50 pF, R LOAD >= 5 kΩ                               | -   | -      | 4              | MS/s |
| PSRR (2)        | Power supply rejection ratio(to V DDA)                             | No R LOAD, C LOAD=50 pF                                       | -   | -90    | -75            | dB   |

(1) Based on characterization, not tested in production.

(2) Guaranteed by design, not tested in production.

## 4.16. I2C characteristics

Table 4-38. I2C characteristics (1)(2)

| Symbol        | Parameter                 | Conditions   | Standard mode - Min   | Standard mode - Max   | Fast mode - Min   | Fast mode - Max   | Unit   |
|---------------|---------------------------|--------------|-----------------------|-----------------------|-------------------|-------------------|--------|
| t SCL (H)     | SCL clock high time       | -            | 4.0                   | -                     | 0.6               | -                 | μs     |
| t SCL (L)     | SCL clock low time        | -            | 4.7                   | -                     | 1.3               | -                 | μs     |
| t SUI (SDA)   | SDA setup time            | -            | 250                   | -                     | 100               | -                 | ns     |
| t h (SDA)     | SDA data hold time        | -            | 0 (3)                 | 3450                  | 0                 | 900               | ns     |
| t i (SDA/SCL) | SDA and SCL rise time     | -            | -                     | 1000                  | -                 | 300               | ns     |
| t i (SDA/SCL) | SDA and SCL fail time     | -            | -                     | 300                   | -                 | 300               | ns     |
| t h (STA)     | Start condition hold time | -            | 4.0                   | -                     | 0.6               | -                 | μs     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p89_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol   | Parameter                               | Conditions   |   Standard mode - Min | Standard mode - Max   |   Fast mode - Min | Fast mode - Max   | Unit   |
|----------|-----------------------------------------|--------------|-----------------------|-----------------------|-------------------|-------------------|--------|
| tSu(STA) | Repeated Start condition setup time     | -            |                   4.7 | -                     |               0.6 | -                 | μs     |
| tSu(STO) | Stop condition setup time               | -            |                   4.0 | -                     |               0.6 | -                 | μs     |
| tbuff    | Stop to Start condition time (bus free) | -            |                   4.7 | -                     |               1.3 | -                 | μs     |

(1) Guaranteed by design, not tested in production.

(2) To ensure the standard mode I2C frequency, fECK1 must be at least 2 MHz. To ensure the fast mode I2C frequency, fECK1 must be at least 4 MHz.

(3) The device should provide a data hold time of 300 ns at least in order to bridge the undefined region of the falling edge of SCL.

## Figure 4-7. I2C bus timing diagram

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p89_pic2.png)

Electrical diagram

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p90_pic1.png)

Logo

## 4.17. SPI characteristics

Table 4-39. Standard SPI characteristics (1)

| Symbol          | Parameter                | Conditions                               | Min             | Typ             | Max             | Unit            |
|-----------------|--------------------------|------------------------------------------|-----------------|-----------------|-----------------|-----------------|
| f SCK           | SCK clock frequency      | -                                        | -               | -               | 30              | MHz             |
| t SCK(H)        | SCK clock high time      | Master mode, f PCKx = 100 MHz, presc = 4 | 18              | 20              | 22              | ns              |
| t SCK(L)        | SCK clock low time       | Master mode, f PCKx = 100 MHz, presc = 4 | 18              | 20              | 22              | ns              |
| SPI master mode | SPI master mode          | SPI master mode                          | SPI master mode | SPI master mode | SPI master mode | SPI master mode |
| t v(MO)         | Data output valid time   | -                                        | -               | 7               | -               | ns              |
| t h(MO)         | Data output hold time    | -                                        | -               | 4               | -               | ns              |
| t s U(MI)       | Data input setup time    | -                                        | 2.2             | -               | -               | ns              |
| t h(MI)         | Data input hold time     | -                                        | 0               | -               | -               | ns              |
| SPI slave mode  | SPI slave mode           | SPI slave mode                           | SPI slave mode  | SPI slave mode  | SPI slave mode  | SPI slave mode  |
| t s U(NSS)      | NSS enable setup time    | -                                        | 0               | -               | -               | ns              |
| t h(NSS)        | NSS enable hold time     | -                                        | 3               | -               | -               | ns              |
| t a(SO)         | Data output access time  | -                                        | -               | 9               | -               | ns              |
| t dIS(SO)       | Data output disable time | -                                        | -               | 8               | -               | ns              |
| t v(SO)         | Data output valid time   | -                                        | -               | 10              | -               | ns              |
| t h(SO)         | Data output hold time    | -                                        | -               | 10              | -               | ns              |
| t s U(SI)       | Data input setup time    | -                                        | 0               | -               | -               | ns              |
| t h(SI)         | Data input hold time     | -                                        | 2               | -               | -               | ns              |

(1) Based on characterization, not tested in production.

Figure 4-8. SPI timing diagram - master mode

|                     | sck    |
|---------------------|--------|
| SCK (CKPH=0 CKPL=0) | sck    |
| SCK (CKPH=0 CKPL=1) | sck    |
| SCK (CKPH=1 CKPL=0) | sck    |
| SCK (CKPH=1 CKPL=1) | sck    |
| LSU(M)              | LSU(M) |
| MISO                | DPI    |
| LF=1,FF 16=0        | DPI    |
| MOSI                | DPI    |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p91_pic1.png)

Logo

## Figure 4-9. SPI timing diagram - slave mode

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p91_pic2.png)

Electrical diagram

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p92_pic1.png)

Logo

## 4.18. I2S characteristics

Table 4-40. I2S characteristics (1)(2)

| Symbol      | Parameter                        | Conditions                                            | Min   | Typ   | Max   | Unit   |
|-------------|----------------------------------|-------------------------------------------------------|-------|-------|-------|--------|
| f_CK        | Clock frequency                  | Master mode (data: 16 bits, Audio frequency = 96 kHz) | -     | 3.078 | -     | MHz    |
| f_CK        | Clock frequency                  | Slave mode                                            | -     | 10    | -     | MHz    |
| t_H         | Clock high time                  | -                                                     | -     | 162   | -     | ns     |
| t_L         | Clock low time                   | -                                                     | -     | 163   | -     | ns     |
| t_v(WS)     | WS valid time                    | Master mode                                           | -     | 2     | -     | ns     |
| t_h(WS)     | WS hold time                     | Master mode                                           | -     | 2     | -     | ns     |
| t_su(WS)    | WS setup time                    | Slave mode                                            | 0     | -     | -     | ns     |
| t_h(WS)     | WS hold time                     | Slave mode                                            | 3     | -     | -     | ns     |
| Ducy(SCK)   | I2S slave input clock duty cycle | Slave mode                                            | -     | 50    | -     | %      |
| t_SU(SD_MR) | Data input setup time            | Master mode                                           | 0     | -     | -     | ns     |
| t_su(SD_SR) | Data input setup time            | Slave mode                                            | 0     | -     | -     | ns     |
| t_h(SD_MR)  | Data input hold time             | Master receiver                                       | 1     | -     | -     | ns     |
| t_h(SD_MR)  | Data input hold time             | Slave receiver                                        | 3     | -     | -     | ns     |
| t_v(SD_ST)  | Data output valid time           | Slave transmitter (after enable edge)                 | -     | 12    | -     | ns     |
| t_h(SD_ST)  | Data output hold time            | Slave transmitter (after enable edge)                 | -     | 10    | -     | ns     |
| t_v(SD_MT)  | Data output valid time           | Master transmitter (after enable edge)                | -     | 10    | -     | ns     |
| t_h(SD_MT)  | Data output hold time            | Master transmitter (after enable edge)                | -     | 7     | -     | ns     |

(1) Guaranteed by design, not tested in production.

(2) Based on characterization, not tested in production.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p93_pic1.png)

Logo

## Figure 4-10. I2S timing diagram - master mode

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p93_pic2.png)

Electrical diagram

## Figure 4-11. I2S timing diagram - slave mode

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p93_pic3.png)

Electrical diagram

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p94_pic1.png)

Logo

## 4.19. USART characteristics

Table 4-41. USART characteristics (1)

| Symbol   | Parameter           | Conditions       | Min   | Typ   | Max   | Unit   |
|----------|---------------------|------------------|-------|-------|-------|--------|
| f_SCK    | SCK clock frequency | f_PCLKx = 84 MHz | -     | -     | 42    | MHz    |
| t_SCK(H) | SCK clock high time | f_PCLKx = 84 MHz | 11.9  | -     | -     | ns     |
| t_SCK(L) | SCK clock low time  | f_PCLKx = 84 MHz | 11.9  | -     | -     | ns     |

(1) Guaranteed by design, not tested in production.

## 4.20. SDIO characteristics

Table 4-42. SDIO characteristics (1)(2)

| Symbol                                                  | Parameter                                               | Conditions                                              | Min                                                     | Typ                                                     | Max                                                     | Unit                                                    |
|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|---------------------------------------------------------|
| f_PPL(3)                                                | Clock frequency in data transfer mode                   | -                                                       | 0                                                       | -                                                       | 48                                                      | MHz                                                     |
| t_W(CKL)(3)                                             | Clock low time                                          | f_pP = 48 MHz                                           | 10.5                                                    | 11                                                      | -                                                       | ns                                                      |
| t_W(CKH)(3)                                             | Clock high time                                         | f_pP = 48 MHz                                           | 9.5                                                     | 10                                                      | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  | CMD, D inputs (referenced to CK) in MMC and SD HS mode  |
| t_ISU(4)                                                | Input setup time HS                                     | f_pP = 48 MHz                                           | 4                                                       | -                                                       | -                                                       | ns                                                      |
| t_IH(4)                                                 | Input hold time HS                                      | f_pP = 48 MHz                                           | 3                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode | CMD, D outputs (referenced to CK) in MMC and SD HS mode |
| t_OV(3)                                                 | Output valid time HS                                    | f_pP = 48 MHz                                           | -                                                       | -                                                       | 13.8                                                    | ns                                                      |
| t_OH(3)                                                 | Output hold time HS                                     | f_pP = 48 MHz                                           | 12                                                      | -                                                       | -                                                       | ns                                                      |
| CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     | CMD, D inputs (referenced to CK) in SD default mode     |
| t_ISUD(4)                                               | Input setup time SD                                     | f_pP = 24 MHz                                           | 3                                                       | -                                                       | -                                                       | ns                                                      |
| t_HHD(4)                                                | Input hold time SD                                      | f_pP = 24 MHz                                           | 3                                                       | -                                                       | -                                                       | ns                                                      |
| CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    | CMD, D outputs (referenced to CK) in SD default mode    |
| t_OVD(3)                                                | Output valid default time SD                            | f_pP = 24 MHz                                           | -                                                       | 2.4                                                     | 2.8                                                     | ns                                                      |
| t_OHD(3)                                                | Output hold default time SD                             | f_pP = 24 MHz                                           | 0.8                                                     | -                                                       | -                                                       | ns                                                      |

(1) CLK timing is measured at 50% of VDD.

(2) Capacitive load C L = 30 pF.

(3) Based on characterization, not tested in production.

(4) Guaranteed by design, not tested in production.

## 4.21. CAN characteristics

Refer to Table 4-27. I/O port DC characteristics (1)(3) for more details on the input/output alternate function characteristics (CANTX and CANRX).

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p95_pic1.png)

Logo

## 4.22. USBFS characteristics

Table 4-43. USBFS start up time

| Symbol       | Parameter          |   Max | Unit   |
|--------------|--------------------|-------|--------|
| tSTARTUP (1) | USBFS startup time |     1 | μs     |

(1) Guaranteed by design, not tested in production.

Table 4-44. USBFS DC electrical characteristics

| Symbol            | Parameter                                       | Conditions                      | Min                   | Typ   | Max   | Unit   |    |
|-------------------|-------------------------------------------------|---------------------------------|-----------------------|-------|-------|--------|----|
| Input levels (1)  | VDD                                             | USBFS operating voltage         | -                     | 3     | -     | 3.6    | V  |
| Input levels (1)  | VDI                                             | Differential input sensitivity  | -                     | 0.2   | -     | -      | V  |
| Input levels (1)  | VCM                                             | Differential common mode range  | Includes VDI range    | 0.8   | -     | 2.5    | V  |
| Input levels (1)  | VSE                                             | Single ended receiver threshold | -                     | 1.3   | -     | 2.0    |    |
| Output levels (2) | VOL                                             | Static output level low         | RL of 1.0 kΩ to 3.6 V | -     | 0.06  | 0.3    | V  |
| Output levels (2) | VOH                                             | Static output level high        | RL of 15 kΩ to VSS    | 2.8   | 3.3   | 3.6    | V  |
| RPD (2)           | PA11, PA12(USBFS_DM/DP) PB14, PB15(USBHS_DM/DP) | VIN = VDD                       | 17                    | 21    | 25    | kΩ     | V  |
| RPD (2)           | PA9(USBFS_VBUS) PB13(USBHS_VBUS)                | 0.72                            | 0.9                   | 1.1   |       |        |    |
| RPU (2)           | PA11, PA12(USBFS_DM/DP) PB14, PB15(USBHS_DM/DP) | VIN = VSS                       | 1.2                   | 1.5   | 1.8   |        |    |
| RPU (2)           | PA9(USBFS_VBUS) PB13(USBHS_VBUS)                | VIN = VSS                       | 0.24                  | 0.3   | 0.33  |        |    |

(1) Guaranteed by design, not tested in production.

(2) Based on characterization, not tested in production.

Table 4-45. USBFS full speed-electrical characteristics (1)

| Symbol   | Parameter                       | Conditions   |   Min | Typ   |   Max | Unit   |
|----------|---------------------------------|--------------|-------|-------|-------|--------|
| tR       | Rise time                       | CL = 50 pF   |     4 | -     |    20 | ns     |
| tE       | Fall time                       | CL = 50 pF   |     4 | -     |    20 | ns     |
| tRFM     | Rise / fall time matching       | tR / tF      |    90 | -     |   110 | %      |
| VCRS     | Output signal crossover voltage | -            |   1.3 | -     |   2.0 | V      |

(1) Guaranteed by design, not tested in production.

Figure 4-12. USBFS timings: definition of data signal rise and fall time

| Differential data lines   | Crossover points   |
|---------------------------|--------------------|
| VCRS                      |                    |
| VSS                       |                    |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p96_pic1.png)

Logo

## 4.23. USBHS characteristics

Table 61. USBHS clock timing parameters (1)

| Symbol      | Parameter                                                    |        | Min   | Typ    | Max   | Unit   |
|-------------|--------------------------------------------------------------|--------|-------|--------|-------|--------|
| VDD         | USBHS operating voltage                                      |    3.0 | -     | 3.6    | V     |        |
| fHCLK       | fHCLK value to guarantee proper operation of USBHS interface |     30 | -     | -      | MHz   |        |
| FSTART_BBIT | Frequency (first transition) 8-bit +/- 10%                   |     54 | 60    | 66     | MHz   |        |
| FSTEADY     | Frequency (steady state) +/-500 ppm                          |  59.97 | 60    | 60.63  | MHz   |        |
| DSTART_BBIT | Duty cycle (first transition) 8-bit +/- 10%                  |     40 | 50    | 60     | %     |        |
| DSTEADY     | Duty cycle (steady state) +/-500 ppm                         | 49.975 | 50    | 50.025 | %     |        |

(1) Guaranteed by design, not tested in production.

Table 62. USB-ULPI Dynamic characteristics

| Symbol   | Parameter                                  |     | Min   | Typ   | Max   | Unit   |
|----------|--------------------------------------------|-----|-------|-------|-------|--------|
| tSC      | Control in (ULPI_DIR, ULPI_NXT) setup time | -   | -     | 2     | ns    |        |
| tHC      | Control in (ULPI_DIR, ULPI_NXT) hold time  | 0.5 | -     | -     | ns    |        |
| tSD      | Data in setup time                         | -   | -     | 2     | ns    |        |
| tHD      | Data in hold time                          | 0   | -     | -     | ns    |        |

(1) Guaranteed by design, not tested in production.

## 4.24. TIMER characteristics

Table 4-46. TIMER characteristics (1)

| Symbol     | Parameter                       | Conditions          | Min   | Max         | Unit      |
|------------|---------------------------------|---------------------|-------|-------------|-----------|
| tres       | Timer resolution time           | -                   | 1     | -           | tTIMERCLK |
| tres       | Timer resolution time           | tTIMERCLK = 168 MHz | 5.95  | -           | ns        |
| fEXT       | Timer external clock frequency  | -                   | 0     | tTIMERCLK/2 | MHz       |
| fEXT       | Timer external clock frequency  | tTIMERCLK = 168 MHz | 0     | 84          | MHz       |
| RES        | Timer resolution                | TIMER1 & TIMER4     | -     | 16          | bit       |
| RES        | Timer resolution                | TIMER1 & TIMER4     | -     | 32          | bit       |
| tCOUNTER   | 16-bit counter clock period     | -                   | 1     | 65536       | tTIMERCLK |
| tCOUNTER   | when internal clock is selected | fTIMERCLK = 168 MHz | 0.006 | 390.95      | μs        |
| tMAX_COUNT | Maximum possible count          | -                   | -     | 65536x65536 | tTIMERCLK |
| tMAX_COUNT | Maximum possible count          | fTIMERCLK = 168 MHz | -     | 25.57       | s         |

(1) Guaranteed by design, not tested in production.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p97_pic1.png)

Logo

## 4.25. DCI characteristics

Table 4-47. DCI characteristics (1)

| Symbol          | Parameter                    | Min   | Max   | Unit   |
|-----------------|------------------------------|-------|-------|--------|
| Frequency ratio | DCL_PIXCLK /fHCLK            | -     | 0.4   |        |
| DCL_PIXCLK      | Pixel clock input            | -     | 80    | MHz    |
| DPixel          | Pixel clock input duty cycle | 30    | 70    | %      |
| tsu(DATA)       | Data input setup time        | 2.5   | -     | ns     |
| th(DATA)        | Data input hold time         | 1     | -     | ns     |
| tsu(HS)         | DCL_HS input setup time      | 2     | -     | ns     |
| tsu(VS)         | DCL_VS input setup time      | 2     | -     | ns     |
| th(HS)          | DCL_HS input hold time       | 0.5   | -     | ns     |
| th(VS)          | DCL_VS input hold time       | 0.5   | -     | ns     |

(1) Guaranteed by design, not tested in production.

## 4.26. WDGT characteristics

Table 4-48. FWDGT min/max timeout period at 32 kHz (IRC32K) (1)

| Prescaler divider   | PSC[2:0] bits   |   Min timeout RLD[11:0] = 0x000 |   Max timeout RLD[11:0] = 0xFFF | Unit   |
|---------------------|-----------------|---------------------------------|---------------------------------|--------|
| 1/4                 | 000             |                         0.03125 |                       511.90625 | ms     |
| 1/8                 | 001             |                         0.03125 |                       1023.7812 | ms     |
| 1/16                | 010             |                         0.03125 |                      2047.53125 | ms     |
| 1/32                | 011             |                         0.03125 |                      4095.03125 | ms     |
| 1/64                | 100             |                         0.03125 |                      8190.03125 | ms     |
| 1/128               | 101             |                         0.03125 |                     16380.03125 | ms     |
| 1/256               | 110 or 111      |                         0.03125 |                     32760.03125 | ms     |

(1) Guaranteed by design, not tested in production.

Table 4-49. WWDGT min-max timeout value at 42 MHz (f\_{PCEK}) (1)

| Prescaler divider   |   PSC[1:0] - CNT[6:0] = 0x40 |   Min timeout value - Unit | Unit - CNT[6:0] = 0x7F   |   Max timeout value | Unit   |
|---------------------|------------------------------|----------------------------|--------------------------|---------------------|--------|
| 1/1                 |                           00 |                      97.52 | μs                       |                6.24 | ms     |
| 1/2                 |                           01 |                     195.05 | μs                       |               12.48 | ms     |
| 1/4                 |                           10 |                     390.10 | μs                       |               24.97 | ms     |
| 1/8                 |                           11 |                     780.19 | μs                       |               49.93 | ms     |

(1) Guaranteed by design, not tested in production.

## 4.27. Parameter conditions

Unless otherwise specified, all values given for $V_{DD}=V_{DDA}=3.3V,T_{A}=25^{\circ}C$ .

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p98_pic1.png)

Logo

## 5. Package information

## 5.1. LQFP144 package outline dimensions

Figure 5-1. LQFP144 package outline

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p98_pic2.png)

Cad drawing

Table 5-1. LQFP144 package dimensions

| Symbol   | Min   | Typ   | Max   |
|----------|-------|-------|-------|
| A        | -     | -     | 1.60  |
| A1       | 0.05  | -     | 0.15  |
| A2       | 1.35  | 1.40  | 1.45  |
| A3       | 0.59  | 0.64  | 0.69  |
| b        | 0.18  | -     | 0.26  |
| b1       | 0.17  | 0.20  | 0.23  |
| c        | 0.13  | -     | 0.17  |
| c1       | 0.12  | 0.13  | 0.14  |
| D        | 21.80 | 22.00 | 22.20 |
| D1       | 19.90 | 20.00 | 20.10 |
| E        | 21.80 | 22.00 | 22.20 |
| E1       | 19.90 | 20.00 | 20.10 |
| e        | -     | 0.50  | -     |
| L        | 0.45  | -     | 0.75  |
| L1       | -     | 1.00  | -     |
| θ        | 0°    | -     | 7°    |

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p99_pic1.png)

Logo

## Figure 5-2. LQFP144 recommended footprint

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p99_pic2.png)

Cad drawing

(Original dimensions are in millimeters

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p100_pic1.png)

Logo

## 5.2. BGA100 package outline dimensions

Figure 5-3. BGA100 package outline

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p100_pic2.png)

Cad drawing

Table 5-2. BGA100 package dimensions

| Symbol   | Min   | Typ   | Max   |
|----------|-------|-------|-------|
| A        | -     | -     | 0.84  |
| A1       | 0.13  | 0.18  | 0.23  |
| A2       | 0.53  | 0.58  | 0.63  |
| A3       | -     | 0.40  | -     |
| b        | 0.20  | 0.25  | 0.30  |
| c        | 0.15  | 0.18  | 0.21  |
| D        | 6.90  | 7.00  | 7.10  |
| D1       | -     | 5.50  | -     |
| E        | 6.90  | 7.00  | 7.10  |
| E1       | -     | 5.50  | -     |
| e        | -     | 0.50  | -     |
| L        | -     | 0.625 | -     |
| aaa      | -     | 0.10  | -     |
| ccc      | -     | 0.20  | -     |
| ddd      | -     | 0.08  | -     |
| eee      | -     | 0.15  | -     |
| fff      | -     | 0.08  | -     |

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p101_pic1.png)

Logo

## Figure 5-4. BGA100 recommended footprint

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p101_pic2.png)

Cad drawing

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p102_pic1.png)

Logo

## 5.3. LQFP100 package outline dimensions

Figure 5-5. LQFP100 package outline

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p102_pic2.png)

Cad drawing

Table 5-3. LQFP100 package dimensions

| Symbol   | Min   | Typ   | Max   |
|----------|-------|-------|-------|
| A        | -     | -     | 1.60  |
| A1       | 0.05  | -     | 0.15  |
| A2       | 1.35  | 1.40  | 1.45  |
| A3       | 0.59  | 0.64  | 0.69  |
| b        | 0.18  | -     | 0.26  |
| b1       | 0.17  | 0.20  | 0.23  |
| c        | 0.13  | -     | 0.17  |
| c1       | 0.12  | 0.13  | 0.14  |
| D        | 15.80 | 16.00 | 16.20 |
| D1       | 13.90 | 14.00 | 14.10 |
| E        | 15.80 | 16.00 | 16.20 |
| E1       | 13.90 | 14.00 | 14.10 |
| e        | -     | 0.50  | -     |
| eB       | 15.05 | -     | 15.35 |
| L        | 0.45  | -     | 0.75  |
| L1       | -     | 1.00  | -     |
| θ        | 0°    | -     | 7°    |

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p103_pic1.png)

Logo

## Figure 5-6. LQFP100 recommended footprint

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p103_pic2.png)

Cad drawing

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p104_pic1.png)

Logo

## 5.4. LQFP64 package outline dimensions

Figure 5-7. LQFP64 package outline

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p104_pic2.png)

Cad drawing

Table 5-4. LQFP64 package dimensions

| Symbol   | Min   | Typ   | Max   |
|----------|-------|-------|-------|
| A        | -     | -     | 1.60  |
| A1       | 0.05  | -     | 0.15  |
| A2       | 1.35  | 1.40  | 1.45  |
| A3       | 0.59  | 0.64  | 0.69  |
| b        | 0.18  | -     | 0.26  |
| b1       | 0.17  | 0.20  | 0.23  |
| c        | 0.13  | -     | 0.17  |
| c1       | 0.12  | 0.13  | 0.14  |
| D        | 11.80 | 12.00 | 12.20 |
| D1       | 9.90  | 10.00 | 10.10 |
| E        | 11.80 | 12.00 | 12.20 |
| E1       | 9.90  | 10.00 | 10.10 |
| e        | -     | 0.50  | -     |
| eB       | 11.25 | -     | 11.45 |
| L        | 0.45  | -     | 0.75  |
| L1       | -     | 1.00  | -     |
| θ        | 0°    | -     | 7°    |

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p105_pic1.png)

Logo

## Figure 5-8. LQFP64 recommended footprint

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p105_pic2.png)

Cad drawing

(Original dimensions are in millimeters)

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p106_pic1.png)

Logo

## 5.5. Thermal characteristics

Thermal resistance is used to characterize the thermal performance of the package device, which is represented by the Greek letter " θ ". For semiconductor devices, thermal resistance represents the steady-state temperature rise of the chip junction due to the heat dissipated on the chip surface.

$\theta_{\text{JA}}$ : Thermal resistance, junction-to-ambient.

$\theta_{\text{JB}}$ : Thermal resistance, junction-to-board.

$\theta_{\text{UC}}$ : Thermal resistance, junction-to-case.

$\psi_{\text{JB}}$ : Thermal characterization parameter, junction-to-board.

$\psi_{\text{JT}}$ : Thermal characterization parameter, junction-to-top center.

$$\theta_{\text{JA}}=(T_{\text{J}}-T_{\text{A}})/P_{\text{D}}\tag{5-1}$$

$$\theta_{\text{JB}}=(T_{\text{J}}-T_{\text{B}})/P_{\text{D}}\tag{5-2}$$

$$\theta_{\text{JC}}=(T_{\text{J}}-T_{\text{C}})/P_{\text{D}}\tag{5-3}$$

Where, $T_{J}$ = Junction temperature.

$T_{A}$ = Ambient temperature

$T_{B}$ = Board temperature

$T_{C}$ = Case temperature which is monitoring on package surface

$P_{D}$ = Total power dissipation

$\theta_{\text{JA}}$ represents the resistance of the heat flows from the heating junction to ambient air. It is an indicator of package heat dissipation capability. Lower $\theta_{\text{JA}}$ can be considerate as better overall thermal performance. $\theta_{\text{JA}}$ is generally used to estimate junction temperature.

$\theta_{\text{JB}}$ is used to measure the heat flow resistance between the chip surface and the PCB board.

$\theta_{\text{JC}}$ represents the thermal resistance between the chip surface and the package top case. $\theta_{\text{JC}}$ is mainly used to estimate the heat dissipation of the system (using heat sink or other heat dissipation methods outside the device package).

Table 5-5. Package thermal characteristics(1)

| Symbol                 | Condition                    | Package   |   Value | Unit   |
|------------------------|------------------------------|-----------|---------|--------|
| $$\theta_{\text{JA}}$$ | Natural convection, 2S2P PCB | LQFP144   |   48.76 | °C/W   |
| $$\theta_{\text{JA}}$$ | Natural convection, 2S2P PCB | BGA100    |   78.32 | °C/W   |
| $$\theta_{\text{JA}}$$ | Natural convection, 2S2P PCB | LQFP100   |   57.42 | °C/W   |
| $$\theta_{\text{JB}}$$ | Cold plate, 2S2P PCB         | LQFP64    |   51.81 | °C/W   |
| $$\theta_{\text{JB}}$$ | Cold plate, 2S2P PCB         | LQFP144   |   35.00 | °C/W   |
| $$\theta_{\text{JB}}$$ | Cold plate, 2S2P PCB         | BGA100    |   55.27 | °C/W   |
| $$\theta_{\text{JB}}$$ | Cold plate, 2S2P PCB         | LQFP100   |   31.68 | °C/W   |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p107_pic1.png)

Logo

## GD32F405xx Datasheet

| Symbol   | Condition                    | Package   |   Value | Unit   |
|----------|------------------------------|-----------|---------|--------|
| θ JC     | Cold plate, 2S2P PCB         | LQFP64    |   33.36 | °C/W   |
| θ JC     | Cold plate, 2S2P PCB         | LQFP144   |   12.03 | °C/W   |
| θ JC     | Cold plate, 2S2P PCB         | BGA100    |   20.15 | °C/W   |
| θ JC     | Cold plate, 2S2P PCB         | LQFP100   |   13.85 | °C/W   |
| θ JC     | Cold plate, 2S2P PCB         | LQFP64    |   11.25 | °C/W   |
| Ψ JB     | Natural convection, 2S2P PCB | LQFP144   |   35.32 | °C/W   |
| Ψ JB     | Natural convection, 2S2P PCB | BGA100    |   55.74 | °C/W   |
| Ψ JB     | Natural convection, 2S2P PCB | LQFP100   |   41.28 | °C/W   |
| Ψ JB     | Natural convection, 2S2P PCB | LQFP64    |   33.53 | °C/W   |
| Ψ JT     | Natural convection, 2S2P PCB | LQFP144   |    1.86 | °C/W   |
| Ψ JT     | Natural convection, 2S2P PCB | BGA100    |    1.74 | °C/W   |
| Ψ JT     | Natural convection, 2S2P PCB | LQFP100   |    0.75 | °C/W   |
| Ψ JT     | Natural convection, 2S2P PCB | LQFP64    |    0.49 | °C/W   |

(1) Thermal characteristics are based on simulation, and meet JEDEC specification.

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p108_pic1.png)

Logo

## 6. Ordering information

Table 6-1. Part ordering code for GD32F405xx devices

| Ordering code   |   Flash (KB) | Package   | Package type   | Temperature operating range   |
|-----------------|--------------|-----------|----------------|-------------------------------|
| GD32F405ZKT6    |         3072 | LQFP144   | Green          | Industrial -40°C to +85°C     |
| GD32F405ZGT6    |         1024 | LQFP144   | Green          | Industrial -40°C to +85°C     |
| GD32F405VKH6    |         3072 | BGA100    | Green          | Industrial -40°C to +85°C     |
| GD32F405VGH6    |         1024 | BGA100    | Green          | Industrial -40°C to +85°C     |
| GD32F405VKT6    |         3072 | LQFP100   | Green          | Industrial -40°C to +85°C     |
| GD32F405VGT6    |         1024 | LQFP100   | Green          | Industrial -40°C to +85°C     |
| GD32F405RKT6    |         3072 | LQFP64    | Green          | Industrial -40°C to +85°C     |
| GD32F405RGT6    |         1024 | LQFP64    | Green          | Industrial -40°C to +85°C     |
| GD32F405RET6    |          512 | LQFP64    | Green          | Industrial -40°C to +85°C     |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p109_pic1.png)

Logo

## 7. Revision history

Table 7-1. Revision history

|   Revision No. | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Date          |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
|            1.0 | 1. Initial Release                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         | Oct. 25, 2016 |
|            1.1 | 1. Repair history accumulation error                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       | Jan.24, 2018  |
|            2.0 | 1. Repair history accumulation error and electrical characteristics updated                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | May.19, 2020  |
|            2.1 | 1. Update BGA100 parameter A max in Table 5-1 BGA176 package dimensions, the value changes from 0.84mm to 0.89mm. 2. Update Memory characteristics in Table 4-24. Flash memory characteristics. 3. Modify the DCMI to DCI in chapter DCI characteristics. 4. Modify LDO in run mode to LDO in normal power and normal driver mode, LDO in low power mode to LDO in normal power and low driver mode, Main LDO in under drive mode to LDO in low power and normal drive mode, Low Power LDO in under driver mode to LDO in low power and low drive mode in Table 4-7. Power consumption characteristics(2)(3)(4)(5) 5. Modify the second DAC_OUT min to DAC_OUT max in Table 4-36. DAC characteristics. 6. Changed the range of TSTG from -55+150°C to -65-150°C in Table 4-1. Absolute maximum ratings(1)(4). 7. Delete Fast mode Plus and add parameter tq(STA), tq(STO) and tbuff, update I2C Timing diagram in I2C characteristics. 8. Update the SPI Timing diagram in chapter SPI characteristics. 1. Correct the value of VREFP in Table 4-28. ADC characteristics. 1. Update Table 4-1. Absolute maximum ratings(1)(4). Table 4-5. Table 4-7 Power consumption characteristics(2)(3)(4)(5) Table 4-11. Power supply supervisor characteristics and Table 4-12. ESD characteristics(1) 2. Update Figure 4-8. SPI timing diagram - master mode, Figure 4-9. SPI timing diagram - slave mode, Figure 4-10. I2S timing diagram - master mode, Figure 4-11. I2S timing diagram - slave mode, Table 4-39. Standard SPI characteristics(1) and Table 4-40. | May.25, 2021  |
|            2.2 | 1. Correct the value of VREFP in Table 4-28. ADC characteristics.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | Oct.18, 2021  |
|            2.3 | 1. Update Table 4-1. Absolute maximum ratings(1)(4). Table 4-5. Table 4-7 Power consumption characteristics(2)(3)(4)(5) Table 4-11. Power supply supervisor characteristics and Table 4-12. ESD characteristics(1) 2. Update Figure 4-8. SPI timing diagram - master mode, Figure 4-9. SPI timing diagram - slave mode, Figure 4-10. I2S timing diagram - master mode, Figure 4-11. I2S timing diagram - slave mode, Table 4-39. Standard SPI characteristics(1) and Table 4-40                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | Jul.12, 2022  |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p110_pic1.png)

Logo

## GD32F405xx Datasheet

| Revision No.   | Description                                                                                                                                                                                                                                                            | Date          |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
|                | I2S characteristics(1/2)                                                                                                                                                                                                                                               |               |
|                | 3. Update Table 4-20. Low speed internal clock (IRC32K) characteristics, Table 4-26. NRST pin characteristics and Table 4-28. I/O port AC characteristics(1/2)                                                                                                         |               |
|                | 4. Add Figure 4-4. Recommended PDR ON pin circuit and Table 4-10. EMI characteristics(1)                                                                                                                                                                               |               |
|                | 5. Update Table 4-38. I2C characteristics(1/2) and Table 4-41. USART characteristics(1)                                                                                                                                                                                |               |
|                | 6. Update Figure 5-4. BGA 100 recommended footprint and Figure 5-8. LQFP64 recommended footprint                                                                                                                                                                       |               |
|                | 1. Add notes for Table 4-2. DC operating conditions and Table 4-7. Power consumption characteristics(3/4)(5/6) and update Table 4-7. Power consumption characteristics(2/3)(3/4)(5/6)                                                                                  | Jan. 4, 2023  |
|                | 2. Update Table 4-25. Flash memory characteristics(1)                                                                                                                                                                                                                  |               |
|                | 3. Add description of EMI and Table 4-25. EMI characteristics(1)                                                                                                                                                                                                       |               |
|                | 4. Update Figure 4-7. I2C bus timing diagram                                                                                                                                                                                                                           |               |
|                | 1. Update clock tree                                                                                                                                                                                                                                                   |               |
|                | 2. Modify Table 2-3. GD32F405Zx LQFP144 pin definitions, Table 2-4. GD32F405Vx LQFP100 pin definitions, Table 2-5. GD32F405Vx BGA100 pin definitions, Table 2-6. GD32F405Rx LQFP64 pin definitions and Figure 4-1. Recommended power supply decoupling capacitors(1/2) | Jul. 8, 2023  |
|                | 1. Modify description note(3) of Table 4-26. I/O port DC characteristics(1/2)                                                                                                                                                                                          | Jul. 15, 2024 |
|                | 2. Modify Table 4-27. I/O port DC characteristics(1/3)                                                                                                                                                                                                                 |               |
|                | 3. Modify Figure 5-1. LQFP144 package outline, Figure 5-5. LQFP100 package outline and Figure 5-7. LQFP64 package outline                                                                                                                                              | Jan. 23, 2025 |
|                | 1. Update the note on VREFP power up timing in Table 4-29. ADC characteristic.                                                                                                                                                                                         |               |
|                | 2. Modify DAC to DACO in chapter 2. Device-overview.                                                                                                                                                                                                                   |               |
|                | 3. Update the parameters fPLOUT and fVCO in Table 4-21. PLL characteristic. Table 4-22. PLL2S characteristic and Table 4-23. PLLSAI characteristic.                                                                                                                    |               |
|                | 4. Update Figure 4-4. Recommended PDR ON pin circuit and note.                                                                                                                                                                                                         |               |
|                | 5. Update description in chapter 3.13. Serial peripheral interface and 3.14 Universal                                                                                                                                                                                  |               |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p111_pic1.png)

Logo

## GD32F405xx Datasheet

|   Revision No. | Description                                                                                                                                                                                                                                                                                                                                                                                  | Date          |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
|                | synchronous/asynchronous receiver transmitter (USART/UART). 6. Update the description of tb(DATA) in Table 4-47. DCI characteristics(1)                                                                                                                                                                                                                                                      |               |
|            2.8 | 1. Change 1.2V domain to V$_{CORE}$ domain in chapter 3.5. Power saving modes. 2. Update Table 4-2. DC operating conditions. 3. Update Table 4-5. Start-up timings of Operating conditions(1)2(2) and Table 4-6. Power saving mode wakeup timings characteristics(1). 4. Correct the typos in Table 4-16. Low speed external clock (LXTAL) generated from a crystal/ceramic characteristics. | Jan. 26, 2026 |
|            2.9 | 1. Add conditions description to tbET in Table 7-2. Flash memory characteristics 2. In section 3.3, modify the VSSA description to: VSSA: 0V 3. In section 3.4, add usage notes/precautions for the USART BOOT pin.                                                                                                                                                                          | July 29, 2026 |

![figure](GD32F405xx_Datasheet_Rev2.9_artifacts/p112_pic1.png)

Logo

## Important Notice

This document is the property of GigaDevice Semiconductor Inc. and its subsidiaries (the "Company"). This document, including any product of the Company described in this document (the "Product"), is owned by the Company according to the laws of the People's Republic of China and other applicable laws. The Company reserves all rights under such laws and no Intellectual Property Rights are transferred (either wholly or partially) or licensed by the Company (either expressly or impliedly) herein. The names and brands of third party referred thereto (if any) are the property of their respective owner and referred to for identification purposes only.

To the maximum extent permitted by applicable law, the Company makes no representations or warranties of any kind, express or implied, with regard to the merchantability and the fitness for a particular purpose of the Product, nor does the Company assume any liability arising out of the application or use of any Product. Any information provided in this document is provided only for reference purposes. It is the sole responsibility of the user of this document to determine whether the Product is suitable and fit for its applications and products planned, and properly design, program, and test the functionality and safety of its applications and products planned using the Product. The Product is designed, developed, and/or manufactured for ordinary business, industrial, personal, and/or household applications only, and the Product is not designed or intended for use in (i) safety critical applications such as weapons systems, nuclear facilities, atomic energy controller, combustion controller, aeronautic or aerospace applications, traffic signal instruments, pollution control or hazardous substance management; (ii) life-support systems, other medical equipment or systems (including life support equipment and surgical implants); (iii) automotive applications or environments, including but not limited to applications for active and passive safety of automobiles (regardless of front market or aftermarket), for example, EPS, braking, ADAS (camera/fusion), EMS, TCU, BMS, BSG, TPMS, Airbag, Suspension, DMS, ICMS, Domain, ESC, DCDC, e-clutch, advanced-lighting, etc... Automobile herein means a vehicle propelled by a self-contained motor, engine or the like, such as, without limitation, cars, trucks, motorcycles, electric cars, and other transportation devices; and/or (iv) other uses where the failure of the device or the Product can reasonably be expected to result in personal injury, death, or severe property or environmental damage (collectively "Unintended Uses"). Customers shall take any and all actions to ensure the Product meets the applicable laws and regulations. The Company is not liable for, in whole or in part, and customers shall hereby release the Company as well as its suppliers and/or distributors from, any claim, damage, or other liability arising from or related to all Unintended Uses of the Product. Customers shall indemnify and hold the Company, and its officers, employees, subsidiaries, affiliates as well as its suppliers and/or distributors harmless from and against all claims, costs, damages, and other liabilities, including claims for personal injury or death, arising from or related to any Unintended Uses of the Product.

Information in this document is provided solely in connection with the Product. The Company reserves the right to make changes, corrections, modifications or improvements to this document and the Product described herein at any time without notice. The Company shall have no responsibility whatsoever for conflicts or incompatibilities arising from future changes to them. Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2026 GigaDevice Semiconductor Inc. - All rights reserved
---

## Source notes
- Source: `GigaDevice/GD32F405xx_Datasheet_Rev2.9.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `GD32F405xx_Datasheet_Rev2.9_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 7

~~~~text
Table 4-49. WWDGT min-max timeout value at 42 MHz (fPCLK1)(1) .......................................................... 96
~~~~

### Supplement page 11

~~~~text
IBUSDBUSSBUS
IVREF
~~~~

### Supplement page 13

~~~~text
144143142141140139138137136135134133
132131130129128127126125124123122121
25NRST 84
119118117116115114113112111110109 PA14
~~~~

### Supplement page 14

~~~~text
25PA2 PB1251
50VDD PA14
16PA2 PB1233
~~~~

### Supplement page 17

~~~~text
0x2007 0000 - 0x3FFF FFFF Reserved
0x2003 0000 - 0x2006 FFFF Reserved
0x2000 0000 - 0x2001 BFFF SRAM0(112KB)
~~~~

### Supplement page 18

~~~~text
CK_PLLP
PCLK2
PCLK1
CK_ADCX to ADC0,1,2
SCS[1:0]
RTCSRC[1:0]
CK_PLLP
CKOUT0SEL[1:0]
CKOUT0DIV
CK_I2Sx
to I2SPeripheral enable
CK_PLLP
CKOUT1SEL[1:0]
CKOUT1DIV
CK48M
to USBHS ULPIPeripheral enable
1CK48M
CK48MSEL
PLL48MSEL
EMBPHY
PLLSEL
40 MHz maxADC
ADCCK[2]
~~~~

### Supplement page 55

~~~~text
same time, and including 64 KB of TCM (tightly-coupled memory) data RAM that can be
an interrupt as a warning message for leading the MCU into security.
~~~~

### Supplement page 65

~~~~text
VREFN1 μF
~~~~

### Supplement page 70

~~~~text
IBAT
- 1.98 - μA
~~~~

### Supplement page 72

~~~~text
Peripherials(5) Typical consumption at TA = 25 ℃
~~~~

### Supplement page 74

~~~~text
(4) System clock = fHCLK = 168 MHz, fAPB1 = fHCLK/4, fAPB2 = fHCLK/2, fADCCLK = fAPB2/4, ADON bit is set to 1.
~~~~

### Supplement page 75

~~~~text
VLVDhyst(2) LVD hystersis - - 100 - mV
VPDRhyst(2) PDR hysteresis - - 600 - mV
VBORhyst(2) BOR hysteresis - - 100 - mV
~~~~

### Supplement page 77

~~~~text
IDDHXTAL(1) Crystal or ceramic operating
VHXTALH(2) OSCIN input pin high level
VHXTALL(2) OSCIN input pin low level voltage VSS - 0.3 VDD V
~~~~

### Supplement page 78

~~~~text
IDDLXTAL (1) Crystal or ceramic operating current LXTALDRI = 0 - 0.9 - μA LXTALDRI = 1 - 1.5 -
VLXTALH(2) OSC32IN input pin high level voltage - 0.7 VDD - VDD
VLXTALL(2) OSC32IN input pin low level voltage - VSS - 0.3 VDD
~~~~

### Supplement page 79

~~~~text
ACCIRC16M
tSUIRC16M(1) IRC16M oscillator startup
tSUIRC48M(1) IRC48M oscillator startup
~~~~

### Supplement page 81

~~~~text
- - - - 215-1 -
~~~~

### Supplement page 82

~~~~text
 214
tERASE16kB Sector(16kB) erase time
ms tERASE64kB Sector(64kB) erase time - 300 4000
tERASE128kB Sector(128kB) erase time - 600 8000
~~~~

### Supplement page 83

~~~~text
RPU10 kΩ
GND
100 nFK
~~~~

### Supplement page 84

~~~~text
160
~~~~

### Supplement page 85

~~~~text
If (tr + tf)   2/3 T, then maximum frequency is achieved .
 The duty cycle is (45%-55%)when  loaded by 50 pF
VAIN(1) Analog input voltage 16 external;3 internal 0 - VDDA V
~~~~

### Supplement page 88

~~~~text
IDDVREFP(1) DAC current consumption in quiescent mode
~~~~

### Supplement page 89

~~~~text
(2) To ensure the standard mode I2C frequency, fPCLK1 must be at least 2 MHz. To ensure the fast mode I2C
frequency, fPCLK1 must be at least 4 MHz.
~~~~

### Supplement page 93

~~~~text
CPOL=0
CPOL=1
CPOL=0
CPOL=1
~~~~

### Supplement page 94

~~~~text
tIHD(4) Input hold time SD fpp = 24 MHz 3 - - ns
~~~~

### Supplement page 96

~~~~text
Table 62. USB-ULPI Dynammic characteristics
- 1 - tTIMERxCLK
fTIMERxCLK = 168 MHz 5.95 - ns
- 0 fTIMERxCLK/2 MHz
fTIMERxCLK = 168 MHz 0 84 MHz
- 1 65536 tTIMERxCLK
fTIMERxCLK = 168 MHz 0.006 390.95 μs
- - 65536x65536 tTIMERxCLK
fTIMERxCLK = 168 MHz - 25.57 s
~~~~

### Supplement page 97

~~~~text
Table 4-49. WWDGT min-max timeout value at 42 MHz (fPCLK1)(1)
~~~~

### Supplement page 98

~~~~text
73108
WITH PLATING
BASE METAL
~~~~

### Supplement page 99

~~~~text
22.70
20.30
22.70
17.80
1.20
~~~~

### Supplement page 100

~~~~text
PIN 1 CORNER
BOTTOM VIEW
SEATING PLANE
LASER MARK
23456789101112
SEATING PLANE
PIN 1 CORNER
~~~~

### Supplement page 101

~~~~text
Dpad
Pitch 0.50 mm
Dpad 0.25 mm
Dsm 0.35 mm
~~~~

### Supplement page 102

~~~~text
AA2
5175
BASE METAL
WITH PLATING
~~~~

### Supplement page 103

~~~~text
16.70
14.30
16.70
12.30
1.20
~~~~

### Supplement page 104

~~~~text
AA2
3348
BASE METAL
WITH PLATING
~~~~

### Supplement page 105

~~~~text
12.70
10.30
12.70
7.80
1.20
~~~~

### Supplement page 110

~~~~text
Table 4-23. PLLSAl characteristic.
~~~~

### Supplement page 111

~~~~text
6. Update the descripton of th(DATA) in Table 4-47. DCI
1. Change 1.2V domaon to VCORE domain in chapter 3.5.
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
GigaDevice Semiconductor Inc.
Arm®  Cortex® -M4 32-bit MCU
~~~~

### Count supplement page 2

~~~~text
List of Tables .................................................................................................................. 5
1. General description ................................................................................................. 7
2.2. Block diagram ............................................................................................................ 10
2.3. Pinouts and pin assignment ..................................................................................... 11
2.5. Clock tree ................................................................................................................... 17
2.6. Pin definitions ............................................................................................................ 18
2.6.1. GD32F405Zx LQFP144 pin definitions ................................................................................. 18
2.6.2. GD32F405Vx LQFP100 pin definitions................................................................................. 26
2.6.3. GD32F405Vx BGA100 pin definitions .................................................................................. 33
2.6.4. GD32F405Rx LQFP64 pin definitions .................................................................................. 40
2.6.5. GD32F405xx pin alternate functions .................................................................................... 46
3. Functional description .......................................................................................... 53
3.1. Arm®  Cortex®-M4 core ............................................................................................... 53
3.3. Clock, reset and supply management ...................................................................... 54
3.4. Boot modes ................................................................................................................ 55
3.6. Analog to digital converter (ADC) ............................................................................ 56
3.7. Digital to analog converter (DAC) ............................................................................. 56
3.8. DMA ............................................................................................................................ 56
3.9. General-purpose inputs/outputs (GPIOs) ................................................................ 57
3.10. Timers and PWM generation ................................................................................. 57
3.11. Real time clock (RTC) and backup registers ........................................................ 58
3.12. Inter-integrated circuit (I2C) .................................................................................. 59
3.13. Serial peripheral interface (SPI) ............................................................................ 59
~~~~

### Count supplement page 3

~~~~text
3.15. Inter-IC sound (I2S) ................................................................................................ 60
3.16. Universal serial bus full-speed interface (USBFS) ............................................... 60
3.17. Universal serial bus high-speed interface (USBHS) ............................................ 61
3.18. Controller area network (CAN) .............................................................................. 61
3.19. Secure digital input and output card interface (SDIO) ......................................... 61
3.21. Debug mode ........................................................................................................... 62
3.22. Package and operation temperature ..................................................................... 62
4. Electrical characteristics ....................................................................................... 63
4.1. Absolute maximum ratings ....................................................................................... 63
4.6. Electrical sensitivity .................................................................................................. 75
4.7. External clock characteristics .................................................................................. 75
4.10. Memory characteristics ......................................................................................... 81
4.11. NRST pin characteristics ....................................................................................... 81
4.12. GPIO characteristics .............................................................................................. 82
~~~~

### Count supplement page 4

~~~~text
4.26. WDGT characteristics ............................................................................................ 96
4.27. Parameter conditions ............................................................................................. 96
5.1. LQFP144 package outline dimensions ..................................................................... 97
5.2. BGA100 package outline dimensions ...................................................................... 99
6. Ordering information ........................................................................................... 107
7. Revision history ................................................................................................... 108
~~~~

### Count supplement page 5

~~~~text
Figure 2-1. GD32F405xx block diagram .................................................................................................. 10
Figure 2-2. GD32F405Vx BGA100 pinouts .............................................................................................. 11
Figure 2-3. GD32F405Zx LQFP144 pinouts ............................................................................................. 12
Figure 2-5. GD32F405Rx LQFP64 pinouts .............................................................................................. 13
Figure 2-6. GD32F405xx clock tree .......................................................................................................... 17
Figure 4-1. Recommended power supply decoupling capacitors(1) (2) .................................................. 64
Figure 4-2. Typical supply current consumption in Run mode ............................................................ 70
Figure 4-3. Typical supply current consumption in Sleep mode .......................................................... 71
Figure 4-4. Recommended PDR_ON pin circuit ..................................................................................... 75
Figure 4-5. Recommended external NRST pin circuit(1) ......................................................................... 82
Figure 4-6. I/O port AC characteristics definition ................................................................................... 83
Figure 4-7. I2C bus timing diagram.......................................................................................................... 88
Figure 4-9. SPI timing diagram - slave mode .......................................................................................... 90
Figure 4-10. I2S timing diagram - master mode ..................................................................................... 92
Figure 4-12. USBFS timings: definition of data signal rise and fall time............................................. 94
Figure 5-1. LQFP144 package outline ..................................................................................................... 97
Figure 5-6. LQFP100 recommended footprint ...................................................................................... 102
~~~~

### Count supplement page 6

~~~~text
Table 2-3. GD32F405Zx LQFP144 pin definitions ................................................................................... 18
Table 2-4. GD32F405Vx LQFP100 pin definitions ................................................................................... 26
Table 2-5. GD32F405Vx BGA100 pin definitions .................................................................................... 33
Table 2-6. GD32F405Rx LQFP64 pin definitions .................................................................................... 40
Table 2-7. Port A alternate functions summary ...................................................................................... 46
Table 2-8. Port B alternate functions summary ...................................................................................... 47
Table 2-9. Port C alternate functions summary ...................................................................................... 48
Table 2-10. Port D alternate functions summary .................................................................................... 49
Table 2-11. Port E alternate functions summary .................................................................................... 50
Table 2-12. Port F alternate functions summary .................................................................................... 51
Table 2-13. Port G alternate functions summary .................................................................................... 51
Table 2-14. Port H alternate functions summary .................................................................................... 52
Table 4-3. Clock frequency(1) .................................................................................................................... 64
Table 4-10. EMI characteristics(1).............................................................................................................. 73
Table 4-18. High speed internal clock (IRC16M) characteristics .......................................................... 78
Table 4-20. Low speed internal clock (IRC32K) characteristics ........................................................... 79
Table 4-22. PLLI2S characteristics .......................................................................................................... 80
Table 4-26. NRST pin characteristics ...................................................................................................... 81
~~~~

### Count supplement page 7

~~~~text
Table 4-27. I/O port DC characteristics(1)(3) .............................................................................................. 82
Table 4-28. I/O port AC characteristics(1)(2) .............................................................................................. 83
Table 4-29. ADC characteristics ............................................................................................................... 84
Table 4-30. ADC RAIN max for fADC = 40 MHz(2) ........................................................................................ 85
Table 4-31. ADC dynamic accuracy at fADC = 30 MHz(1) .......................................................................... 85
Table 4-32. ADC dynamic accuracy at fADC = 30 MHz(1) .......................................................................... 85
Table 4-33. ADC dynamic accuracy at fADC = 36 MHz(1) .......................................................................... 85
Table 4-34. ADC dynamic accuracy at fADC = 40 MHz(1) .......................................................................... 85
Table 4-35. ADC static accuracy at fADC = 15 MHz(1) ................................................................................ 86
Table 4-36. Temperature sensor characteristics(1) ................................................................................. 86
Table 4-37. DAC characteristics ............................................................................................................... 86
Table 4-38. I2C characteristics(1)(2) ............................................................................................................ 87
Table 4-39. Standard SPI characteristics(1) ............................................................................................. 89
Table 4-41. USART characteristics(1) ....................................................................................................... 93
Table 4-43. USBFS start up time .............................................................................................................. 94
Table 4-44. USBFS DC electrical characteristics ................................................................................... 94
Table 4-45. USBFS full speed-electrical characteristics(1) ..................................................................... 94
Table 4-48. FWDGT min/max timeout period at 32 kHz (IRC32K)(1) ...................................................... 96
Table 4-49. WWDGT min-max timeout value at 42 MHz (fPCLK1)(1) .......................................................... 96
~~~~

### Count supplement page 8

~~~~text
The GD32F405xx device belongs to the connectivity line of GD32 MCU family. It is a new 32-
bit general-purpose microcontroller based on the Arm®  Cortex® -M4 RISC core with best cost-
performance ratio in terms of enhanced processing capacity, reduced power consumption
single precision floating point math operations and supports all Arm®  single precision
The GD32F405xx device incorporates the Arm®  Cortex® -M4 32-bit processor core operating
range of enhanced I/Os and peripherals connected to two APB buses. The devices offer up
peripherals as Digital camera interface (DCI) is included.
systems, graphic display, automotive navigation, drone, IoT and so on.
~~~~

### Count supplement page 9

~~~~text
Code area (KB) 512 512 512 512 512 512 512 512 512
Data area (KB) 0 512 2560 512 2560 512 2560 512 2560
~~~~

### Count supplement page 11

~~~~text
Powered By VBAT
TPIU SW/JTAG
Fmax: 168MHz
DMA0
M
DMA1
AHB Interconnect Matrix (Fmax=168MHz)
FMC
TCMSRAM
SRAM1
AHB2 Peripherals
TRNG DCI USBFS
AHB1 Peripherals
BKPSRAM CRC GPIO RCU
APB2  (Fmax=84MHz)
EXTI
SYSCFG
ADC0~2
APB1  (Fmax=42MHz)
TIMER13
TIMER12
TIMER11
TIMER6
TIMER5
TIMER4
PMU
FWDGT
CTC DAC0
AHB Interconnect Matrix (Fmax=168MHz)
Powered By VDDA
SAR
Powered By VDDA
PLLs
Powered By LDO (1.2V)
PDR
LDO
Powered By VDD
~~~~

### Count supplement page 12

~~~~text
GigaDevice GD32F405Vx
PE3 PE1 PB8 PD7 PD5
PE4 PE2 PB9 PB7 PB6 PD6
PE5 PE0 PB5 NC
PE6 VSS PA9 PA8 PC9
VSS VSS
PH1/O
SCOU
PC0
PC1 PC2
PC3 PA2
PA0-
WKUP PA3 PA6
PA1 PA4 PA7 PB0 PB1 PE7 PE9
B
E
K
PB4 PB3 PA12
PD4 PD3 PD1 PC12
PC13 VDD PD2 PD0
PC14
PC15 NC
PA5
VDDA PE13
PB14
NC
VSS
PC6
PB13
PB12
PC4
PC5 PB2 PE8 PB10
PD9 PB15
PC8
BOOT0
VBAT
VDD
NRST PDR_ ON
VSSA
VREFN
VREFP
PA15 PA14 PA13
PC10 PA11
PC11 PA10
VDD VDD
PD15 PD14 PD13
PD12 PD11 PD10
PB11
PE10 PE12
PE11 PE14 PE15
PH0/O
SCIN
~~~~

### Count supplement page 13

~~~~text
Figure 2-3. GD32F405Zx LQFP144 pinouts
38 39 40 41 42 43 44 45 46 47 48 49
PF7
PH1/OSCOUT
PC6
PD15
PD14
PA3
VSS
VDD
PA4
PA5
PA6
PA7
PC4
PC5
PB0
PB1
PB2
VDD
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
GigaDevice GD32F405Zx
50 51 52 53 55 56 57 58 59 60 61
PF11
PF12
PF13
PF14
PF15
PG0
PG1
PE7
PE9
VDD
VSS
NC
PA10
PG14
PG13
PG12
PG11
PG10
PG9
PD6
VBAT
PC13-TAMPER-RTC
PC14-OSC32IN
PC15-OSC32OUT
PH0/OSCIN
VSS
VSS
VDD
PF6
PG15
VDD
VSSA
PA1
PA2
PC0
PC1
PC2
PC3
VREFP
VDDA 33
37 63 64 65 66 67 68 69 70 71 72
PD13
PD12
PD11
PD10
PD9
PD8
PB15
PB14
PB13
PB12
PD3
PD2
PC12
PC11
PF8
PF9
PF10
PA0_WKUP
VSS
VDD
PE8
VSS
VDD
PE10
PE11
PE12
PE13
PE14
PE15
PB10
PB11
NC
VDD
VDD
VSS
VDD
VSS
VDD
VSS
VDD
~~~~

### Count supplement page 14

~~~~text
26 27 28 29 30 31 32 33 34 35 36 37
PH0/OSCIN
PH1/OSCOUT
VDD
VSSA
PA1
PC6
PD8
PB15
PB14
PB13
PA3
VSS
VDD
PA4
PA5
PA6
PA7
PC4
PC5
PB0
PB1
VDD
VSS
PB9
PB8
BOOT0
PB4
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
PB11
NC
VDD
NC
PD3
VBAT
PC15-OSC32OUT
VDD
PA0-WKUP
PC0
PC1
PC2
PC3
VREFP
VDDA
PD6
Figure 2-5. GD32F405Rx LQFP64 pinouts
VSSA
PA1
PC6
PB15
PB14
PB13
PA3
VDD
PA4
PA5
PA6
PA7
PC4
PC5
PB0
VDD
GigaDevice GD32F405Rx
29 30 31 32
PB10
PB11
NC
VDD
NC
52 51 50 49
VBAT
PC15-OSC32OUT
PA0-WKUP
VDD
PC0
PC1
PC2
PC3
VDDA
PH1/OSCOUT
PH0/OSCIN
~~~~

### Count supplement page 15

~~~~text
Pre-defined
0xC000 0000 - 0xDFFF FFFF Reserved
0x5006 0800 - 0x5006 0BFF TRNG
0x5005 0400 - 0x5006 07FF Reserved
~~~~

### Count supplement page 16

~~~~text
0x4000 C800 - 0x4000 FFFF Reserved
0x4000 C400 - 0x4000 C7FF IREF
0x4000 8000 - 0x4000 C3FF Reserved
0x4000 7400 - 0x4000 77FF DAC0
~~~~

### Count supplement page 17

~~~~text
0x4000 3000 - 0x4000 33FF FWDGT
0x2002 0000 - 0x2002 FFFF Reserved
0x2001 C000 - 0x2001 FFFF SRAM1(16KB)
0x1FFE C010 - 0x1FFE FFFF Reserved
~~~~

### Count supplement page 18

~~~~text
Monitor
CK_SYS
168 MHz max
Prescaler
168 MHz max
Prescaler
CK_APB1 x1
x2 or x4
Prescaler
CK_APB2 x1
 x2 or x4
84 MHz max
Peripheral enable
Peripheral enable
TIMERx enable
CK_TIMERx
TIMERx enable
CK_TIMERx
AHB enable
CK_CST
FCLK
(free running clock)
32.768 KHz
LXTAL OSC
xN
/Q
120 MHz max
xN
/Q
PLLI2S
xN
/Q
to I2SPeripheral enable
I2SSEL
CK_SYS
CK_PLLI2SR
USB HS PHY clock 24Mhz to 60Mhz
/PSC
I2S_CKIN
Prescaler
Prescaler
~~~~

### Count supplement page 19

~~~~text
2.6.1. GD32F405Zx LQFP144 pin definitions
Table 2-3. GD32F405Zx LQFP144 pin definitions
VBAT 6 P - Default: VBAT
Additional: RTC_TAMP0, RTC_OUT, RTC_TS
~~~~

### Count supplement page 20

~~~~text
VDD 17 P - Default: VDD
PH0/OSCI
N
PH1/OSCO
UT
Additional: ADC012_IN10
Additional: ADC012_IN13
~~~~

### Count supplement page 21

~~~~text
VDD 30 P - Default: VDD
VSSA 31 P - Default: VSSA
VREFP 32 P - Default: VREFP
VDDA 33 P - Default: VDDA
I2S_CKIN, USART1_TX, EVENTOUT
VDD 39 P - Default: VDD
PA4 40 I/O
Alternate: SPI0_NSS, SPI2_NSS, I2S2_WS, USART1_CK,
~~~~

### Count supplement page 22

~~~~text
PF12 50 I/O 5VT
VDD 52 P - Default: VDD
~~~~

### Count supplement page 23

~~~~text
VDD 62 P - Default: VDD
PB11 70 I/O 5VT
VDD 72 P - Default: VDD
I2S1_WS, USART2_CK, CAN1_RX, USBHS_ULPI_D5,
~~~~

### Count supplement page 24

~~~~text
VDD 84 P - Default: VDD
VDD 95 P - Default: VDD
~~~~

### Count supplement page 25

~~~~text
Default: JTMS, SWDIO, PA13
VDD 108 P - Default: VDD
I2S2_WS, USART0_TX, EVENTOUT
~~~~

### Count supplement page 26

~~~~text
Alternate: SPI1_NSS, I2S1_WS, CAN0_TX, EVENTOUT
PD3 117 I/O 5VT
VDD 121 P - Default: VDD
PD6 122 I/O 5VT
VDD 131 P - Default: VDD
~~~~

### Count supplement page 27

~~~~text
I2C0_SDA, SPI1_NSS, I2S1_WS, CAN0_TX, SDIO_D5,
VDD 144 P - Default: VDD
~~~~

### Count supplement page 28

~~~~text
VBAT 6 P - Default: VBAT
Additional: RTC_TAMP0, RTC_OUT, RTC_TS
OSC32O
UT
VDD 11 P - Default: VDD
N
~~~~

### Count supplement page 29

~~~~text
VDD 19 P - Default: VDD
VSSA 20 P - Default: VSSA
VREFP 21 P - Default: VREFP
VDDA 22 P - Default: VDDA
VDD 28 P - Default: VDD
PA5 30 I/O
~~~~

### Count supplement page 31

~~~~text
VDD 50 P - Default: VDD
~~~~

### Count supplement page 32

~~~~text
PA11 70 I/O 5VT
VDD 75 P - Default: VDD
~~~~

### Count supplement page 34

~~~~text
VDD 100 P - Default: VDD
PE3 A1 I/O 5VT
PE4 B1 I/O 5VT
C1 I/O 5VT
Additional: RTC_TAMP0, RTC_OUT, RTC_TS
~~~~

### Count supplement page 35

~~~~text
E1 I/O 5VT
VDD G2 P - Default: VDD
N
F1 I/O 5VT
NRST H2 - - Default: NRST
PC0 H1 I/O 5VT
VREFN K1 P - Default: VREFN
VREFP L1 P - Default: VREFP
VDDA M1 P - Default: VDDA
~~~~

### Count supplement page 37

~~~~text
VDD G12 P - Default: VDD
~~~~

### Count supplement page 39

~~~~text
VDD G11 P - Default: VDD
~~~~

### Count supplement page 40

~~~~text
PB8 A3 I/O 5VT
PE1 A2 I/O 5VT Default: PE1
~~~~

### Count supplement page 41

~~~~text
PDR_ON H3 P - Default: PDR_ON
VDD C4 P - Default: VDD
2.6.4. GD32F405Rx LQFP64 pin definitions
Table 2-6. GD32F405Rx LQFP64 pin definitions
Additional: RTC_TAMP0, RTC_OUT, RTC_TS
~~~~

### Count supplement page 42

~~~~text
VDDA 13 P - Default: VDDA
VDD 19 P - Default: VDD
~~~~

### Count supplement page 43

~~~~text
VDD 32 P - Default: VDD
~~~~

### Count supplement page 44

~~~~text
VDD 48 P - Default: VDD
~~~~

### Count supplement page 45

~~~~text
PA15 50 I/O 5VT
~~~~

### Count supplement page 46

~~~~text
VDD 64 P - Default: VDD
~~~~

### Count supplement page 47

~~~~text
H0/TIMER
H0
TIMER7_E
TI    USART1_ CTS UART3_T X       EVENTOU T
PA1  TIMER1_C H1 TIMER4_C H1     USART1_ RTS UART3_R X       EVENTOU T
PA2  TIMER1_C H2 TIMER4_C H2 TIMER8_C H0  I2S_CKIN  USART1_ TX        EVENTOU T
PA3  TIMER1_C H3 TIMER4_C H3 TIMER8_C H1  I2S1_MCK  USART1_ RX   USBHS_U LPI_D0     EVENTOU T
PA4      SPI0_NSS SPI2_NSS/ I2S2_WS USART1_ CK     USBHS_S OF DCI_HSYN C  EVENTOU T
H0/TIMER
 TIMER7_C H0_ON  SPI0_SCK     USBHS_U LPI_CK     EVENTOU T
PA6  TIMER0_B RKIN TIMER2_C H0 TIMER7_B RKIN  SPI0_MIS O I2S1_MCK   TIMER12_ CH0   SDIO_CM D DCI_PIXC LK  EVENTOU T
PA7  TIMER0_C H0_ON TIMER2_C H1 TIMER7_C H0_ON  SPI0_MOS I    TIMER13_ CH0      EVENTOU T
PA8 CK_OUT0 TIMER0_C H0   I2C2_SCL   USART0_ CK  CTC_SYN C USBFS_S OF  SDIO_D1   EVENTOU T
PA9  TIMER0_C H1   I2C2_SMB A SPI1_SCK/ I2S1_CK  USART0_ TX     SDIO_D2 DCI_D0  EVENTOU T
PA10  TIMER0_C H2   I2C2_TXF RAME   USART0_ RX   USBFS_ID   DCI_D1  EVENTOU T
PA11  TIMER0_C H3      USART0_ CTS USART5_ TX CAN0_RX USBFS_D M     EVENTOU T
PA12  TIMER0_E TI      USART0_ RTS USART5_ RX CAN0_TX USBFS_D P     EVENTOU T
PA13 JTMS/SW DIO               EVENTOU T
PA14 JTCK/SW CLK               EVENTOU T
   SPI0_NSS SPI2_NSS/ I2S2_WS USART0_ TX        EVENTOU T
~~~~

### Count supplement page 48

~~~~text
Table 2-8. Port B alternate functions summary
PB0  TIMER0_C H1_ON TIMER2_C H2 TIMER7_C H1_ON    SPI2_MOS I/I2S2_SD   USBHS_U LPI_D1  SDIO_D1   EVENTOU T
PB1  TIMER0_C H2_ON TIMER2_C H3 TIMER7_C H2_ON       USBHS_U LPI_D2  SDIO_D2   EVENTOU T
PB2  TIMER1_C H3      SPI2_MOS I/I2S2_SD   USBHS_U LPI_D4  SDIO_CK   EVENTOU T
PB3 JTDO/TRA CESWO TIMER1_C H1    SPI0_SCK SPI2_SCK/ I2S2_CK USART0_ RX  I2C1_SDA      EVENTOU T
PB4 NJTRST  TIMER2_C H0  I2C0_TXF RAME SPI0_MIS O SPI2_MIS O I2S2_ADD _SD  I2C2_SDA   SDIO_D0   EVENTOU T
PB5   TIMER2_C H1  I2C0_SMB A SPI0_MOS I SPI2_MOS I/I2S2_SD   CAN1_RX USBHS_U LPI_D7   DCI_D10  EVENTOU T
PB6   TIMER3_C H0  I2C0_SCL   USART0_ TX  CAN1_TX    DCI_D5  EVENTOU T
PB7   TIMER3_C H1  I2C0_SDA   USART0_ RX      DCI_VSYN C  EVENTOU T
H0 I2C0_SCL     CAN0_RX   SDIO_D4 DCI_D6  EVENTOU T
PB9  TIMER1_C H1 TIMER3_C H3 TIMER10_ CH0 I2C0_SDA SPI1_NSS/ I2S1_WS    CAN0_TX   SDIO_D5 DCI_D7  EVENTOU T
PB10  TIMER1_C H2   I2C1_SCL SPI1_SCK/ I2S1_CK I2S2_MCK USART2_ TX   USBHS_U LPI_D3  SDIO_D7   EVENTOU T
PB11  TIMER1_C H3   I2C1_SDA I2S_CKIN  USART2_ RX   USBHS_U LPI_D4     EVENTOU T
PB12  TIMER0_B RKIN   I2C1_SMB A SPI1_NSS/ I2S1_WS  USART2_ CK  CAN1_RX USBHS_U LPI_D5  USBHS_ID   EVENTOU T
PB13  TIMER0_C H0_ON   I2C1_TXF RAME SPI1_SCK/ I2S1_CK  USART2_ CTS  CAN1_TX USBHS_U LPI_D6     EVENTOU T
PB14  TIMER0_C H1_ON  TIMER7_C H1_ON  SPI1_MIS O I2S1_ADD _SD USART2_ RTS  TIMER11_ CH0   USBHS_D M   EVENTOU T
PB15 RTC_REFI N TIMER0_C H2_ON  TIMER7_C H2_ON  SPI1_MOS I/I2S1_SD    TIMER11_ CH1   USBHS_D P   EVENTOU T
~~~~

### Count supplement page 49

~~~~text
PC0           USBHS_U LPI_STP     EVENTO UT
SPI2_MO
SI/I2S2_S
SPI1_MO
SI/I2S1_S
       EVENTO UT
PC2      SPI1_MIS O I2S1_ADD _SD    USBHS_U LPI_DIR     EVENTO UT
SPI1_MO
SI/I2S1_S
    USBHS_U LPI_NXT     EVENTO UT
PC4                EVENTO UT
PC5        USART2_ RX        EVENTO UT
PC6   TIMER2_ CH0 TIMER7_ CH0  I2S1_MC K   USART5_ TX    SDIO_D6 DCI_D0  EVENTO UT
PC7   TIMER2_ CH1 TIMER7_ CH1  SPI1_SCK /I2S1_CK I2S2_MC K  USART5_ RX    SDIO_D7 DCI_D1  EVENTO UT
PC8   TIMER2_ CH2 TIMER7_ CH2     USART5_ CK    SDIO_D0 DCI_D2  EVENTO UT
PC9 CK_OUT1  TIMER2_ CH3 TIMER7_ CH3 I2C2_SDA I2S_CKIN       SDIO_D1 DCI_D3  EVENTO UT
PC10       SPI2_SCK /I2S2_CK USART2_ TX UART3_T X    SDIO_D2 DCI_D8  EVENTO UT
PC11      I2S2_ADD _SD SPI2_MIS O USART2_ RX UART3_R X    SDIO_D3 DCI_D4  EVENTO UT
X    SDIO_CK DCI_D9  EVENTO UT
PC13                EVENTO UT
PC14                EVENTO UT
PC15                EVENTO UT
~~~~

### Count supplement page 50

~~~~text
PD0       SPI2_MOS I/I2S2_SD   CAN0_RX      EVENTOU T
PD1        SPI1_NSS/ I2S1_WS  CAN0_TX      EVENTOU T
PD2   TIMER2_E TI      UART4_R X    SDIO_CM D DCI_D11  EVENTOU T
PD3      SPI1_SCK/ I2S1_CK  USART1_ CTS      DCI_D5  EVENTOU T
PD4        USART1_ RTS        EVENTOU T
PD5        USART1_ TX        EVENTOU T
PD6      SPI2_MOS I/I2S2_SD  USART1_ RX      DCI_D10  EVENTOU T
PD7        USART1_ CK        EVENTOU T
PD8        USART2_ TX        EVENTOU T
PD9        USART2_ RX        EVENTOU T
PD10        USART2_ CK        EVENTOU T
PD11        USART2_ CTS        EVENTOU T
PD12   TIMER3_C H0     USART2_ RTS        EVENTOU T
PD13   TIMER3_C H1             EVENTOU T
PD14   TIMER3_C H2             EVENTOU T
PD15 CTC_SYN C  TIMER3_C H3             EVENTOU T
~~~~

### Count supplement page 51

~~~~text
Table 2-11. Port E alternate functions summary
PE0   TIMER3_E TI           DCI_D2  EVENTOU T
PE1  TIMER0_C H1_ON            DCI_D3  EVENTOU T
PE2                EVENTOU T
PE3                EVENTOU T
PE4              DCI_D4  EVENTOU T
PE5    TIMER8_C H0          DCI_D6  EVENTOU T
PE6    TIMER8_C H1          DCI_D7  EVENTOU T
PE7  TIMER0_E TI              EVENTOU T
PE8  TIMER0_C H0_ON              EVENTOU T
PE9  TIMER0_C H0              EVENTOU T
PE10  TIMER0_C H1_ON              EVENTOU T
PE11  TIMER0_C H1              EVENTOU T
PE12  TIMER0_C H2_ON              EVENTOU T
PE13  TIMER0_C H2              EVENTOU T
PE14  TIMER0_C H3              EVENTOU T
PE15  TIMER0_B RKIN              EVENTOU T
~~~~

### Count supplement page 52

~~~~text
PF0 CTC_SYN C    I2C1_SDA           EVENTOU T
PF1     I2C1_SCL           EVENTOU T
PF2     I2C1_SMB A           EVENTOU T
PF3     I2C1_TXF RAME           EVENTOU T
PF4                EVENTOU T
PF5                EVENTOU T
PF6    TIMER9_C H0            EVENTOU T
PF7    TIMER10_ CH0            EVENTOU T
PF8          TIMER12_ CH0      EVENTOU T
PF9          TIMER13_ CH0      EVENTOU T
PF10              DCI_D11  EVENTOU T
PF11              DCI_D12  EVENTOU T
PF12                EVENTOU T
PF13                EVENTOU T
PF14                EVENTOU T
PF15                EVENTOU T
PG0                EVENTOU T
~~~~

### Count supplement page 53

~~~~text
PG9         USART5_ RX     DCI_VSYN C  EVENTOU T
~~~~

### Count supplement page 54

~~~~text
that Flash size equal to 512K, all memory is no waiting time). A long delay when CPU
~~~~

### Count supplement page 55

~~~~text
the VDD power supply is down. Table 2-2. GD32F405xx memory map shows the memory
remains in reset mode when VDD is below a specified threshold. The embedded low voltage
■ VDD range: 2.6 to 3.6 V, external power supply for I/Os and the internal regulator.
Provided externally through VDD pins.
■ VDDA range: 2.6 to 3.6 V, external analog power supplies for ADC, reset blocks, RCs and
PLL. VDDA and VSSA must be connected to VDD and VSS, respectively.
backup registers (through power switch) when VDD is not present.
~~~~

### Count supplement page 56

~~~~text
In sleep mode, only the clock of CPU core is off. All peripherals continue to operate and
In deep-sleep mode, all clocks in the VCORE domain are off, and all of the high speed
In standby mode, the whole VCORE domain is power off, the LDO is shut down, and all of
IRC16M, HXTAL and PLL are disabled. The contents of SRAM and registers (except
~~~~

### Count supplement page 57

~~~~text
■ Hardware oversampling ratio adjustable from 2x to 256x improves resolution to 16-bit
■ Input voltage range: VREFN to VREFP
19 multiplexed channels: 16 external channels, 1 channel for internal temperature sensor
(VSENSE), 1 channel for internal reference voltage (VREFINT) and 1 channel for external battery
off-loading the related computational burden from the CPU. An analog watchdog block can
be connected to VREFP/VREFN pins. According to the different packages, VREFP pin can
be connected to VDDA pin, or external reference voltage, VREFN pin must be connected to
VSSA pin. For packages without VREFP and VREFN pins, VREFP is internally connected to
VDDA, and VREFN is internally connected to VSSA.
VREFP.
~~~~

### Count supplement page 59

~~~~text
the same functions as the TIMERx timer. It can be synchronized with external signals or to
~~~~

### Count supplement page 60

~~~~text
situation where more than one master attempts to transmit data to the I2C bus at the same
■ Hardware CRC calculation and transmit automatic CRC error checking
~~~~

### Count supplement page 62

~~~~text
It can receive and transmit standard frames with 11-bit identifiers as well as extended frames
~~~~

### Count supplement page 64

~~~~text
VDD External voltage range(2) VSS - 0.3 VSS + 3.6 V
VDDA External analog supply voltage VSSA - 0.3 VSSA + 3.6 V
VIN
Input voltage on 5V tolerant pin(3) VSS - 0.3 VDD + 3.6 V
|ΔVDDX| Variations between different VDD power pins - 50 mV
TA Operating temperature range -40 +85 °C
PD
Power dissipation at TA = 85°C of LQFP144 - 820
Power dissipation at TA = 85°C of BGA100 - 511
Power dissipation at TA = 85°C of LQFP100 - 697
Power dissipation at TA = 85°C of LQFP64 - 772
TSTG Storage temperature range -65 +150 °C
TJ Maximum junction temperature - 125 °C
(3) VIN maximum value cannot exceed 5.5 V.
(4) It is recommended that VDD and VDDA are powered by the same source. The maximum difference between
VDD and VDDA does not exceed 300 mV during power-up and operation.
VDD Supply voltage - 2.6 3.3 3.6 V
VDDA Analog supply voltage Same as VDD 2.6 3.3 3.6 V
Vcore
~~~~

### Count supplement page 65

~~~~text
when VDD is powered on again, it is necessary to refresh the registers of backup domains and enable LXTAL
(3) When both VDD and VBAT are powered simultaneously, it is required that VBAT <= VDD + 0.3 V.
100 nF
N * VDD
4.7 μF + N * 100 nF
10 nF
VDDA
VSSA1 μF
10 nF
VREFP
(1) The VREFP and VREFN pins are only available on no less than 100-pin packages, or else the VREFP and
VREFN pins are not available and internally connected to VDDA and VSSA pins. More details refer to AN056
fHCLK AHB clock frequency - - 168 MHz
fAPB1 APB1 clock frequency - - 42 MHz
fAPB2 APB2 clock frequency - - 84 MHz
tVDD
VDD rise time rate
VDD fall time rate 20 ∞
tstart-up Start-up time  Code area in FLASH = 512 kB 130 140 150 ms
~~~~

### Count supplement page 66

~~~~text
tSleep(2) Wakeup from Sleep mode - 1.5 -
tDeep-sleep(2)
tStandby(3) Wakeup from
instruction under the below conditions: VDD = VDDA = 3.3 V, IRC16M = System clock = 16 MHz.
IDD+IDDA Supply current
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
~~~~

### Count supplement page 67

~~~~text
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
VDD = VDDA = 3.3 V, IRC16M = 16 MHz,
~~~~

### Count supplement page 68

~~~~text
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
VDD = VDDA = 3.3 V, HXTAL = 25 MHz,
~~~~

### Count supplement page 71

~~~~text
(2) Unless otherwise specified, all values given for TA = 25 ℃ and test result is mean value.
~~~~

### Count supplement page 72

~~~~text
Peripherials(5) Typical consumption at TA = 25 ℃
~~~~

### Count supplement page 73

~~~~text
UART3 0.08
ADC1(4) 1.08
~~~~

### Count supplement page 74

~~~~text
(4) System clock = fHCLK = 168 MHz, fAPB1 = fHCLK/4, fAPB2 = fHCLK/2, fADCCLK = fAPB2/4, ADON bit is set to 1.
(5) If there is no other description, then VDD = VDDA = 3.3 V, HXTAL = 25 MHz, system clock = fHCLK = 168 MHz,
fAPB1 = fHCLK/4, fAPB2 = fHCLK/2.
VESD
VDD = 3.3 V, TA = 25 °C
LQFP144, fHCLK = 168 MHz
VFTB
100 pF on VDD and VSS pins
VDD = 3.3 V, TA = 25 °C
LQFP144, fHCLK = 168 MHz
[fHXTAL/fHCLK] Unit
SEMI Peak level
VDD = 3.6 V,  TA = +25 °C,
LQFP100,  fHCLK = 168
VLVD(1) Low voltage
~~~~

### Count supplement page 75

~~~~text
VPOR(1) Power on reset threshold - - 2.40 - V
VPDR(1) Power down reset
VBOR3(2) Brownout level 3 threshold Falling edge - 2.79 - V
VBOR2(2) Brownout level 2 threshold Falling edge - 2.49 - V
VBOR1(2) Brownout level 1 threshold Falling edge - 2.19 - V
tRSTTEMPO(2) Reset temporization - - 2 - ms
~~~~

### Count supplement page 76

~~~~text
10 kΩ
TA=25 °C;
TA=25 °C;
TA=25 °C; JESD78
Vsupply over voltage - - 5.4 V
~~~~

### Count supplement page 77

~~~~text
fHXTAL(1) Crystal or ceramic frequency 2.6 V <= VDD <= 3.6 V 4 8 32 MHz
RF(2) Feedback resistor VDD = 3.3 V - 400 - kΩ
CHXTAL(2) (3)
- - 20 30 pF
Ducy(HXTAL)(2) Crystal or ceramic duty cycle - 30 50 70 %
gm(2) Oscillator transconductance Startup - 25 - mA/V
VDD = 3.3 V, fHCLK =
fIRC16M = 16 MHz
tSUHXTAL(1) Crystal or ceramic startup time VDD = 3.3 V, fHCLK =
fIRC16M = 16 MHz
(3) CHXTAL1 = CHXTAL2 = 2*(CLOAD - CS), For CHXTAL1 and CHXTAL2, it is recommended matching capacitance on OSCIN
and OSCOUT. For CLOAD, it is crystal/ceramic load capacitance, provided by the crystal or ceramic manufacturer.
For CS, it is PCB and MCU pin stray capacitance.
fHXTAL_ext(1) External clock source or oscillator
tH/L(HXTAL) (2) OSCIN high or low time - 5 - - ns
tR/F(HXTAL) (2) OSCIN rise or fall time - - - 10 ns
CIN(2) OSCIN input capacitance - - 5 - pF
~~~~

### Count supplement page 78

~~~~text
fLXTAL(1)
CLXTAL(2) (3)
- - 15 - pF
Ducy(LXTAL)(2) Crystal or ceramic duty cycle - 30 - 70 %
gm(2) Oscillator transconductance Medium low driving capability - 6 - μA/V Higher driving capability - 18 -
tSULXTAL(1) (4) Crystal or ceramic startup time - - 1.8 - s
(3) CLXTAL1 = CLXTAL2 = 2*(CLOAD - CS), For CLXTAL1 and CLXTAL2, it is recommended matching capacitance on OSC32IN
and OSC32OUT. For CLOAD, it is crystal/ceramic load capacitance, provided by the crystal or ceramic
(4) tSULXTAL is the startup time measured from the moment it is enabled (by software) to the 32.768 kHz oscillator
fLXTAL_ext(1) External clock source or oscillator frequency VDD = 3.3 V - 32.768 1000 kHz
tH/L(LXTAL) (2) OSC32IN high or low time - 450 - -
tR/F(LXTAL) (2) OSC32IN rise or fall time - - - 50
CIN(2) OSC32IN input capacitance - - 5 - pF
~~~~

### Count supplement page 79

~~~~text
TA = -40 °C ~ +85 °C(1) -4.0 - +5.0 %
TA = 0 °C ~ +85 °C(1) -2.0 - +2.0 %
VDD = VDDA = 3.3 V, TA =
fHCLK = fHXTAL_PLL = 168 MHz
fHCLK = fHXTAL_PLL = 168 MHz
TA = -40 °C ~ +85 °C(1) -4.0 - +5.0 %
TA = 0 °C ~ +85 °C (1) -3.0 - +3.0 %
TA = 25 °C
~~~~

### Count supplement page 80

~~~~text
fIRC32K(1) Low Speed Internal oscillator
TA = -40 °C ~ +85 °C
IDDIRC32K(2) IRC32K oscillator operating
tSUIRC32K(2) IRC32K oscillator startup
fPLLIN(1) PLL input clock frequency - 1 - 4 MHz
fPLLOUT(2) PLL output clock frequency - 32 - 250 MHz
fVCO(2) PLL VCO output clock
tLOCK(2) PLL lock time VCO freq = 100 MHz - 80 168 μs
IDDA(1)(3) Current consumption on
JitterPLL
(3) System clock = IRC16M = 16 MHz, PLL clock source = IRC16M/2 = 8 MHz, fPLLOUT = 168 MHz.
~~~~

### Count supplement page 81

~~~~text
fPLLIN(1) PLLI2S input clock
fPLLOUT(2) PLLI2S output clock
fVCO(2) PLLI2S VCO output clock
tLOCK(2) PLLI2S lock time VCO freq = 100 MHz - 80 168 μs
IDDA(1)(3) Current consumption on
(3) System clock = IRC16M = 16 MHz, PLL clock source = IRC16M/2 = 8 MHz, fPLLOUT = 168 MHz.
fPLLIN(1) PLLSAI input clock
fPLLOUT(2) PLLSAI output clock
fVCO(2) PLLSAI VCO output clock
tLOCK(2) PLLSAI lock time VCO freq = 100 MHz - 80 168 μs
IDDA(1)(3) Current consumption on
(3) System clock = IRC16M = 16 MHz, PLL clock source = IRC16M/2 = 8 MHz, fPLLOUT = 168 MHz.
fmod Modulation frequency - - - 10 KHz
~~~~

### Count supplement page 82

~~~~text
 fPLLIN
 fmod
The formula above (Equation 1) is SSCG configuration equation.
failure (Endurance) TA = -40 °C ~ +85 °C
tREAD
tRET Data retention time TA=70°C after up to 0 kcycle - 20 - years
tPROG Word programming time TA = -40°C ~ +85 °C - 37.5 180 μs
TA = -40°C ~ +85 °C
tMERASE(512K) Mass erase time TA = -40°C ~ +85 °C - 2.4 32 s
tMERASE(1MB) Mass erase time TA = -40°C ~ +85 °C - 4.8 64 s
tMERASE(2MB) Mass erase time TA = -40°C ~ +85 °C - 9.6 128 s
tMERASE(3MB) Mass erase time TA = -40°C ~ +85 °C - 14.4 192 s
VIL(NRST)(1)  NRST Input low level voltage
VIH(NRST)(1)  NRST Input high level voltage 0.7 VDD - VDD + 0.3
Vhyst(1) Schmidt trigger Voltage hysteresis - 360 - mV
VIL(NRST)(1)  NRST Input low level voltage
VIH(NRST)(1)  NRST Input high level voltage 0.7 VDD - VDD + 0.3
Vhyst(1) Schmidt trigger Voltage hysteresis - 420 - mV
VIL(NRST)(1)  NRST Input low level voltage
VIH(NRST)(1)  NRST Input high level voltage 0.7 VDD - VDD + 0.3
Vhyst(1) Schmidt trigger Voltage hysteresis - 440 - mV
Rpu(2) Pull-up equivalent resistor - - 40 - kΩ
~~~~

### Count supplement page 83

~~~~text
(1) Unless the voltage on NRST pin go below VIL(NRST) level, the device would not generate a reliable reset.
VIL
VIH
VOL
VOL
VOH
VOH
~~~~

### Count supplement page 84

~~~~text
2.6 <= VDD <= 3.6 V, CL = 10
2.6 <= VDD <= 3.6 V, CL = 30
2.6 <=VDD<= 3.6 V, CL = 50
2.6 <=VDD<= 3.6 V, CL = 10
2.6 <=VDD<= 3.6 V, CL = 30
2.6 <=VDD<= 3.6 V, CL = 50
2.6 <=VDD<= 3.6 V, CL = 10
2.6 <=VDD<= 3.6 V, CL = 30
2.6 <=VDD<= 3.6 V, CL = 50
2.6 <=VDD<= 3.6 V, CL = 10
2.6 <=VDD<= 3.6 V, CL = 30
2.6 <=VDD<= 3.6 V, CL = 50
(2) Unless otherwise specified, all test results given for TA = 25 ℃.
~~~~

### Count supplement page 85

~~~~text
tr(IO)ou
tf(IO)out
ON 50pF
If (tr + tf)   2/3 T, then maximum frequency is achieved .
fADC(1) ADC clock - 0.1 - 40 MHz
RAIN(2) External input impedance See Equation 2 - - 52.1 kΩ
RADC(2) Input sampling switch
CADC(2) Input sampling capacitance No pin/pad capacitance
tCAL(2) Calibration time fADC = 40 MHz - 3.275 - μs
ts(2) Sampling time fADC = 40 MHz 0.075 - 12 μs
fADC
tSU(2) Startup time - - - 1 μs
Equation 2: RAIN max formula RAIN
 ln
~~~~

### Count supplement page 87

~~~~text
TL VSENSE linearity with temperature - +/-1.5 - ℃
V25 Voltage at 25 °C - 1.45 - V
RLOAD(2) Resistive load Resistive load with buffer ON 5 - - kΩ
Ro(2) Impedance output Impedance output with buffer
CLOAD(2) Capacitive load Capacitive load with buffer ON - - 50 pF
~~~~

### Count supplement page 88

~~~~text
IDDA(1) DAC current consumption
Tsetting(1) Settling time CLOAD <= 50 pF, RLOAD >= 5 kΩ - 0.5 1 μs
Twakeup(2) Wakeup from off state - - 5 10 μs
CLOAD <= 50 pF, RLOAD >= 5 kΩ - - 4 MS/s
No RLoad, CLOAD=50 pF - -90 -75 dB
tSCL(H) SCL clock high time - 4.0 - 0.6 - μs
tSCL(L) SCL clock low time - 4.7 - 1.3 - μs
tSU(SDA) SDA setup time - 250 - 100 - ns
th(SDA) SDA data hold time - 0(3) 3450 0 900 ns
tr(SDA/SCL) SDA and SCL rise time - - 1000 - 300 ns
tf(SDA/SCL) SDA and SCL fall time - - 300 - 300 ns
th(STA) Start condition hold time - 4.0 - 0.6 - μs
~~~~

### Count supplement page 89

~~~~text
tSU(STA)
tSU(STO) Stop condition setup time - 4.0 - 0.6 - μs
tbuff
tF(SDA)
tR(SDA)
tH(STA)
tSCL(L)
tSCL(H)
tR(SCL)
tF(SCL)
tH(SDA)
tSU(SDA)
tSU(STA)
tSU(STO)
~~~~

### Count supplement page 90

~~~~text
fSCK SCK clock frequency - - - 30 MHz
tSCK(H) SCK clock high time
Master mode, fPCLKx = 100 MHz,
tSCK(L) SCK clock low time
Master mode, fPCLKx = 100 MHz,
tV(MO) Data output valid time - - 7 - ns
tH(MO) Data output hold time - - 4 - ns
tSU(MI) Data input setup time - 2.2 - - ns
tH(MI) Data input hold time - 0 - - ns
tSU(NSS) NSS enable setup time - 0 - - ns
tH(NSS) NSS enable hold time - 3 - - ns
tA(SO) Data output access time - - 9 - ns
tDIS(SO) Data output disable time - - 8 - ns
tV(SO) Data output valid time - - 10 - ns
tH(SO) Data output hold time - - 10 - ns
tSU(SI) Data input setup time - 0 - - ns
tH(SI) Data input hold time - 2 - - ns
SCK (CKPH=0 CKPL=0)
SCK (CKPH=0 CKPL=1)
LF=1,FF16=0
tSCK
tSCK(H)
tH(MI)
tSU(MI)
tV(MO)
 tH(MO)
tSCK(L)
~~~~

### Count supplement page 91

~~~~text
tA(SO)
tSU(NSS)
tV(SO)
tH(SI)
tSU(SI)
tDIS(SO)
tH(NSS)tSCK
tSCK(H)
tSCK(L)
tH(SO)
~~~~

### Count supplement page 92

~~~~text
fCK Clock frequency
tH Clock high time
tL Clock low time - 163 - ns
tV(WS) WS valid time Master mode - 2 - ns
tH(WS) WS hold time Master mode - 2 - ns
tSU(WS) WS setup time Slave mode 0 - - ns
tH(WS) WS hold time Slave mode 3 - - ns
tSU(SD_MR) Data input setup time Master mode 0 - - ns
tsu(SD_SR) Data input setup time Slave mode 0 - - ns
tH(SD_MR)
tH(SD_SR) Slave receiver 3 - - ns
tV(SD_ST) Data output valid time
tH(SD_ST) Data output hold time
tV(SD_MT) Data output valid time
tH(SD_MT) Data output hold time
~~~~

### Count supplement page 93

~~~~text
tCK
tH
tL
tH(SD_MR)
tV(SD_MT) tH(SD_MT)
SD receive
tV(WS)
tH(WS)
tCK
tH
tL
tSU(SD_SR)
tH(SD_SR)
tV(SD_ST) tH(SD_ST)
tH(WS)
~~~~

### Count supplement page 94

~~~~text
fSCK SCK clock frequency fPCLKx = 84 MHz - - 42 MHz
tSCK(H) SCK clock high time fPCLKx = 84 MHz 11.9 - - ns
tSCK(L) SCK clock low time fPCLKx = 84 MHz 11.9 - - ns
fPP(3) Clock frequency in data transfer mode - 0 - 48 MHz
tW(CKL) (3) Clock low time fpp = 48 MHz 10.5 11 - ns
tW(CKH) (3) Clock high time fpp = 48 MHz 9.5 10 - ns
tISU(4) Input setup time HS fpp = 48 MHz 4 - - ns
tIH(4) Input hold time HS fpp = 48 MHz 3 - - ns
tOV(3) Output valid time HS fpp = 48 MHz - - 13.8 ns
tOH(3) Output hold time HS fpp = 48 MHz 12 - - ns
tISUD(4) Input setup time SD fpp = 24 MHz 3 - - ns
tIHD(4) Input hold time SD fpp = 24 MHz 3 - - ns
tOVD(3) Output valid default time SD fpp = 24 MHz - 2.4 2.8 ns
tOHD(3) Output hold default time SD fpp = 24 MHz 0.8 - - ns
(2) Capacitive load CL = 30 pF.
~~~~

### Count supplement page 95

~~~~text
tF Fall time CL = 50 pF 4 - 20 ns
~~~~

### Count supplement page 96

~~~~text
FSTART_8BIT Frequency (first transition) 8-bit +/- 10% 54 60 66 MHz
DSTART_8BIT Duty cycle (first transition) 8-bit +/- 10% 40 50 60 %
~~~~

### Count supplement page 97

~~~~text
Unless otherwise specified, all values given for VDD = VDDA = 3.3 V, TA = 25 °C.
~~~~

### Count supplement page 98

~~~~text
A1 0.05 - 0.15
A3 0.59 0.64 0.69
b 0.18 - 0.26
b1 0.17 0.20 0.23
c1 0.12 0.13 0.14
E 21.80 22.00 22.20
E1 19.90 20.00 20.10
e - 0.50 -
L1 - 1.00 -
A3
A2A
A1
B
e
E1 E
b
DETAIL:   F
L1
cc1
b
b1
SECTION B-BB
0.08
~~~~

### Count supplement page 100

~~~~text
A1 0.13 0.18 0.23
A3 - 0.40 -
b 0.20 0.25 0.30
aaa - 0.10 -
ccc - 0.20 -
ddd - 0.08 -
eee - 0.15 -
fff - 0.08 -
aaa A
B A
aaa B
TOP VIEW
BOTTOM VIEW
SIDE VIEW
DETAIL A
2X
B
B
eee C A B
b
DETAIL A(3:1)
100X
~~~~

### Count supplement page 101

~~~~text
Dsm
Dimension Recommended values
~~~~

### Count supplement page 102

~~~~text
b 0.18 - 0.26
eB 15.05 - 15.35
eb
DETAIL:   F
eB
SECTION B-B
~~~~

### Count supplement page 104

~~~~text
eB 11.25 - 11.45
DETAIL:   F
SECTION B-B
~~~~

### Count supplement page 106

~~~~text
JA=(TJ-TA)/PD                            (5-1)
JB=(TJ-TB)/PD                            (5-2)
JC=(TJ-TC)/PD                            (5-3)
Where, TJ = Junction temperature.
TC = Case temperature which is monitoring on package surface
PD = Total power dissipation
~~~~

### Count supplement page 110

~~~~text
3. Update the parameters fPLLOUT and fVCO in Table 4-21. PLL
~~~~

### Count supplement page 111

~~~~text
1. Add conditions description to tRET in Table 7-2. Flash
~~~~
