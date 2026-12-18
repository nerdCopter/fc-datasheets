# STM32 and AT32 datasheet list

Documents for the MCU, IMU, compass, GPS and radio parts that flight-controller firmware targets, for DMA, timer and pin work.
Every PDF in `ST/`, `Artery/`, `InvenSense/` and `QST/` has a gated markdown copy beside it (`<name>.md`, figures in `<name>_artifacts/`); read the `.md` first. Save PDFs into `<vendor>/` (git-ignored). Fetch tool: `tools/fetch_vendor_pdf.mjs`.

How the links were found: web search results, and the server-delivered HTML of the ST documentation pages and the Artery product page. ST and Artery block plain `curl`; the files were fetched through a real browser session. The "In folder" column is computed from the files present.
Also in `ST/` from earlier: RM0090 Rev 22, ES0182 Rev 19, RM0433 Rev 9, AN5312 Rev 1.

## STM32F4 (F405/F407, F411, F446)

| Document | Description | Link | In folder |
|---|---|---|---|
| DS8626 | STM32F405/407 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f405rg.pdf) | yes |
| RM0383 | STM32F411 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0383-stm32f411xce-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |
| DS10314 | STM32F411 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f411ce.pdf) | yes |
| ES (F411) | STM32F411 errata | [PDF](https://www.st.com/resource/en/errata_sheet/dm00137034-stm32f411xc-and-stm32f411xe-device-limitations-stmicroelectronics.pdf) | yes |
| RM0390 | STM32F446 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0390-stm32f446xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |
| DS10693 | STM32F446 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f446mc.pdf) | yes |
| ES (F446) | STM32F446 errata | [PDF](https://www.st.com/resource/en/errata_sheet/dm00155929.pdf) | yes |
| RM0090 | STM32F405/F407/F415/F417/F427/F437/F429/F439 reference manual (Rev 22) | [PDF](http://www.st.com/web/en/resource/technical/document/reference_manual/DM00031020.pdf) | yes |
| ES0182 | STM32F405/F407/F415/F417 errata (Rev 19) | [PDF](https://www.st.com/resource/en/errata_sheet/es0182-stm32f405407xx-and-stm32f415417xx-device-errata-stmicroelectronics.pdf) | yes |

## STM32F7 (F722, F745/F746, F765)

| Document | Description | Link | In folder |
|---|---|---|---|
| RM0431 | STM32F722/F723 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0431-stm32f72xxx-and-stm32f73xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |
| DS11853 | STM32F722 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f722ic.pdf) | yes |
| ES0360 | STM32F722/F723 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0360-stm32f72xxx-and-stm32f73xxx-device-limitations-stmicroelectronics.pdf) | yes |
| RM0385 | STM32F745/F746 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0385-stm32f75xxx-and-stm32f74xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |
| DS10916 | STM32F745/F746 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f745ie.pdf) | yes |
| ES0290 | STM32F745/F746 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0290-stm32f74xxx-and-stm32f75xxx-device-limitations-stmicroelectronics.pdf) | yes |
| DS11532 | STM32F765 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f765bg.pdf) | yes |
| ES0334 | STM32F765 errata | [PDF](https://www.st.com/resource/en/errata_sheet/dm00257543-stm32f76xxx-and-stm32f77xxx-device-limitations-stmicroelectronics.pdf) | yes |
| RM0410 | STM32F765 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0410-stm32f76xxx-and-stm32f77xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |

## STM32H7 (H743/H750, H723/H725/H730/H735)

| Document | Description | Link | In folder |
|---|---|---|---|
| DS12110 | STM32H743/H750 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32h743vi.pdf) | yes |
| ES0392 | STM32H743/H750 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0392-stm32h742xig-stm32h743xig-stm32h750xb-stm32h753xi-device-errata-stmicroelectronics.pdf) | yes |
| ES0491 | STM32H723/H725/H730/H735 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0491-stm32h72xx73xx-device-errata-stmicroelectronics.pdf) | yes |
| RM0468 | STM32H723/H725/H730/H735 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0468-stm32h723733-stm32h725735-and-stm32h730-value-line-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |
| RM0433 | STM32H742/H743/H753/H750 reference manual (Rev 9; no direct link found, open the documentation page) | [documentation page](https://www.st.com/en/microcontrollers-microprocessors/stm32h743-753/documentation.html) | yes |
| AN5312 | Migration from Rev Y to Rev V for STM32H743/H753/H750 (Rev 1; no direct link found, open the documentation page) | [documentation page](https://www.st.com/en/microcontrollers-microprocessors/stm32h743-753/documentation.html) | yes |

## STM32G4 (G474)

| Document | Description | Link | In folder |
|---|---|---|---|
| DS12288 | STM32G474 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32g474cb.pdf) | yes |
| ES0430 | STM32G474 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0430-stm32g471xx473xx474xx483xx484xx-device-errata-stmicroelectronics.pdf) | yes |
| RM0440 | STM32G4 reference manual (link from a 2020 community post; revision unconfirmed) | [PDF](https://www.st.com/resource/en/reference_manual/dm00355726-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |

## STM32H5 (H562/H563)

| Document | Description | Link | In folder |
|---|---|---|---|
| DS14258 | STM32H562/H563 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32h562ag.pdf) | yes |
| RM0481 | STM32H562/H563 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0481-stm32h523533xx-stm32h543553xx-stm32h562xx-and-stm32h563573xx-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |

## STM32F3 (F303)

| Document | Description | Link | In folder |
|---|---|---|---|
| RM0316 | STM32F303 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0316-stm32f303xbcde-stm32f303x68-stm32f328x8-stm32f358xc-stm32f398xe-advanced-armbased-mcus-stmicroelectronics.pdf) | yes |
| DS9118 | STM32F303 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32f303vc.pdf) | yes |

## STM32N6 (N657)

| Document | Description | Link | In folder |
|---|---|---|---|
| DS14791 | STM32N6x5/N6x7 datasheet (covers N647 and N657) | [PDF](https://www.st.com/resource/en/datasheet/stm32n657a0.pdf) | yes |
| ES0620 | STM32N6 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0620-stm32n6xxxx-device-errata-stmicroelectronics.pdf) | yes |
| RM0486 | STM32N6x5/N6x7 reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0486-stm32n6x5x7xx-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |

## STM32C5 (C562, C591, C5A3)

| Document | Description | Link | In folder |
|---|---|---|---|
| DS14927 | STM32C562 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32c562ke.pdf) | yes |
| DS15136 | STM32C59x (C591) datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32c591cg.pdf) | yes |
| RM0522 | STM32C5 series reference manual | [PDF](https://www.st.com/resource/en/reference_manual/rm0522-stm32c5-series-armbased-32bit-mcus-stmicroelectronics.pdf) | yes |
| ES0661 | STM32C551/C552/C562 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0661-stm32c551xx552xx562xx-device-errata-stmicroelectronics.pdf) | yes |
| ES0677 | STM32C5A3, C593, C591 errata | [PDF](https://www.st.com/resource/en/errata_sheet/es0677-stm32c5a3xg-stm32c593xx-and-stm32c591xx-device-errata-stmicroelectronics.pdf) | yes |
| DS15137 | STM32C5A3 datasheet | [PDF](https://www.st.com/resource/en/datasheet/stm32c5a3zg.pdf) | yes |

## AT32 (Artery)

| Document | Description | Link | In folder |
|---|---|---|---|
| AT32F435/437 DS | AT32F435/F437 datasheet V2.30 | [PDF](https://arterychip.com/file/download/1977) | yes |
| AT32F435/437 RM | AT32F435/F437 reference manual V2.09 | [PDF](https://arterychip.com/file/download/2056) | yes |
| ES0003 | AT32F435/F437 errata V2.0.18 | [PDF](https://arterychip.com/file/download/2233) | yes |
| AN0128 | AT32F435/F437 get started guide V2.0.5 | [PDF](https://arterychip.com/file/download/1563) | yes |
| MG0018 | Migrating from AT32F403A/407 to AT32F435/437 V2.0.3 | [PDF](https://arterychip.com/file/download/2263) | yes |

## Other vendors already stored (no links recorded)

| Folder | File | Description | In folder |
|---|---|---|---|
| InvenSense/ | ps-mpu-6000a-00-mpu-6000-and-mpu-6050-datasheet-v3.4.pdf | MPU-6000 and MPU-6050 datasheet v3.4 | yes |
| QST/ | QMC5883L-Datasheet-QST-1.0.pdf | QMC5883L datasheet 1.0 | yes |
| QST/ | GY-271-module-QMC5883L-de.pdf | GY-271 module (QMC5883L), German | yes |
| Richwave/ | RTC6705.PDF | RTC6705 VTX transmitter datasheet | yes |
| SPRacing/ | SPRacingH7RF-Manual-latest.pdf | SPRacingH7RF manual | yes |

## Per-family documentation pages

These pages list every manual, datasheet, errata sheet and application note of the family.

- [STM32F405/F415](https://www.st.com/en/microcontrollers-microprocessors/stm32f405-415/documentation.html)
- [STM32F411](https://www.st.com/en/microcontrollers-microprocessors/stm32f411/documentation.html)
- [STM32F446](https://www.st.com/en/microcontrollers-microprocessors/stm32f446/documentation.html)
- [STM32F7 series](https://www.st.com/en/microcontrollers-microprocessors/stm32f7-series/documentation.html)
- [STM32F7x7](https://www.st.com/en/microcontrollers-microprocessors/stm32f7x7/documentation.html)
- [STM32H7 series](https://www.st.com/en/microcontrollers-microprocessors/stm32h7-series/documentation.html)
- [STM32H743/H753](https://www.st.com/en/microcontrollers-microprocessors/stm32h743-753/documentation.html)
- [STM32H723/H733](https://www.st.com/en/microcontrollers-microprocessors/stm32h723-733/documentation.html)
- [STM32G4 series](https://www.st.com/en/microcontrollers-microprocessors/stm32g4-series/documentation.html)
- [STM32H563/H573](https://www.st.com/en/microcontrollers-microprocessors/stm32h563-573/documentation.html)
- [AT32F435 product page](https://arterychip.com/en/product/AT32F435.jsp)
- [STM32N6 series](https://www.st.com/en/microcontrollers-microprocessors/stm32n6-series/documentation.html)
- [STM32C5 series](https://www.st.com/en/microcontrollers-microprocessors/stm32c5-series/documentation.html)
- [AT32F437 product page](https://arterychip.com/en/product/AT32F437.jsp)
- [Artery support and downloads](https://arterychip.com/en/support/index.jsp)

## How the files were fetched (method found working, 2026-11-13)

Refused by st.com: `curl` (HTTP/2 INTERNAL_ERROR), headless Chrome, and a page-context `fetch` from headless Chrome. The method below uses a normal, non-headless Chrome (`navigator.webdriver` false, user agent `Chrome`, not `HeadlessChrome`). Prefer a visible window; a hidden browser is allowed only when the reply says so.

**`tools/fetch_vendor_pdf.mjs`** (Node 22+, Chrome and Xvfb, no packages). By default a Chrome window opens on the current display (visible); `--hidden`, placed before the command, runs it on a private virtual display (Xvfb) instead. Both print a NOTICE line saying which. It replaces `HeadlessChrome` in the user agent and fetches inside a page of the same site.
- `links <ST documentation page>...` lists the PDF links of a family. They are in the page's server-delivered HTML, not in the rendered page, so a DOM query misses them.
- `anchors <page-url> [regex]` lists matching anchors. Artery: `https://arterychip.com/en/product/AT32F435.jsp` gives `https://arterychip.com/file/download/<id>` links.
- `get <origin-page-url> <out-dir> <pdf-url>[|file-name]` saves the files and checks `%PDF` and `%%EOF`. An Artery link has no file name, so give one after `|`.
- Tested: 28 ST and 6 Artery files (hidden mode), including a 98 MB manual; re-tested ES0661 in both visible and hidden mode and the Artery errata (hidden), identical to the stored copies.
- Chrome fails when `TMPDIR` is longer than about 100 characters (socket path); the script falls back to `/tmp`.

## BF-supported IMU, compass, MCU parts (second batch)

Fetched with Playwright (Chromium, headless) or `curl`. Each row has a gated `.md` beside the PDF. A mirror host is not the vendor: check the revision before relying on it.

| Folder | File | Part | Source |
|---|---|---|---|
| InvenSense | `ICM-42688-P_PB-000072.pdf` | ICM-42688-P (rev 1.9; the older rev 1.6 copy was removed) | product.tdk.com |
| InvenSense | `ICM-42605_DS-000292.pdf` | ICM-42605 (rev 1.7) | product.tdk.com |
| InvenSense | `ICM-40609-D_DS-000330.pdf` | ICM-40609-D | product.tdk.com |
| InvenSense | `ICM-20602_DS-000176.pdf`, `ICM-20689_DS-000143.pdf` | ICM-20602, ICM-20689 | product.tdk.com |
| InvenSense | `ICM-20649_DS-000192.pdf` | ICM-20649 | download.mikroe.com (mirror) |
| InvenSense | `MPU-6500_PS.pdf`, `MPU-6500_RM.pdf` | MPU-6500 | product.tdk.com; rxelectronics.lv (mirror) |
| InvenSense | `MPU-9250_PS.pdf` | MPU-9250 rev 1.1 | mouser.com (mirror) |
| InvenSense | `IIM-42653_DS.pdf` | IIM-42653 | datasheet.lcsc.com (mirror) |
| Bosch | `BMI160_DS000-09.pdf` | BMI160 | bosch-sensortec.com |
| Bosch | `BMI270_DS000_rev1.5.pdf` | BMI270 rev 1.5 | cdn.sparkfun.com (mirror) |
| Bosch | `BMI323_DS000.pdf` | BMI323 | download.mikroe.com (mirror) |
| Bosch | `BMI423_DS000.pdf` | BMI423 | bosch-sensortec.com |
| Bosch | `BMM350_DS001-27.pdf` | BMM350 compass | mouser.com (mirror) |
| ST | `LSM6DSO_DS12140.pdf`, `LSM6DSV16X_DS13510.pdf`, `LSM6DSV32X.pdf`, `LSM6DSK320X.pdf`, `L3GD20.pdf`, `LIS3MDL.pdf`, `LIS2MDL.pdf` | ST IMUs and compasses | st.com |
| QST | `QMC5883P_Datasheet_RevE.pdf` | QMC5883P rev E | saved by hand (qstcorp.com is unreachable from the author's network) |
| Honeywell | `HMC5883L.pdf` | HMC5883L | media.digikey.com (mirror) |
| Isentek | `IST8310_V1.8.pdf` | IST8310 | assets.isentek.com |
| Memsic | `MMC5603NJ_RevB.pdf` | MMC5603NJ | memsic.com |
| Geehy | `APM32F405_407_V1.4.pdf` | APM32F405/407 | global.geehy.com |
| GigaDevice | `GD32F405xx_Datasheet_Rev2.9.pdf`, `GD32H737xx_Datasheet_Rev2.1.pdf` | GD32F405 rev 2.9, GD32H737 rev 2.1 | www.gd32mcu.com/data/documents/datasheet/ (vendor) |
| RaspberryPi | `RP2350_datasheet.pdf` | RP2350 | datasheets.raspberrypi.com |
| Espressif | `ESP32-S3_datasheet.pdf`, `ESP32-S3_TRM.pdf`, `ESP32-P4_v1.3_datasheet.pdf` | ESP32-S3, ESP32-P4 | espressif.com |
| WCH | `CH32H417DS0_V1.9.pdf` | CH32H417 | ch32-riscv-ug.github.io (mirror) |

Not retrieved: AK8963 and AK09916 (mirrors need a captcha), ICM-56686, ICM-42622-P, GD32F4 and APM32 reference manuals, and the component datasheets listed as deferred in the task notes.

## u-blox protocol specifications (GPS)

Receiver description and interface description documents (UBX protocol), not data sheets. Fetched from content.u-blox.com. Folder `u-blox/`; each has a Docling `.md` beside the PDF.

| Generation | File | Source URL |
|---|---|---|
| u-blox 6 | `u-blox6_ReceiverDescrProtSpec_GPS.G6-SW-10018.pdf` | https://content.u-blox.com/sites/default/files/products/documents/u-blox6_ReceiverDescrProtSpec_(GPS.G6-SW-10018)_Public.pdf |
| u-blox 7 (V14) | `u-blox7-V14_ReceiverDescrProtSpec_GPS.G7-SW-12001.pdf` | https://content.u-blox.com/sites/default/files/products/documents/u-blox7-V14_ReceiverDescriptionProtocolSpec_(GPS.G7-SW-12001)_Public.pdf |
| u-blox 8 / M8 | `u-blox8-M8_ReceiverDescrProtSpec_UBX-13003221.pdf` | https://content.u-blox.com/sites/default/files/products/documents/u-blox8-M8_ReceiverDescrProtSpec_UBX-13003221.pdf |
| M9 SPG 4.04 | `u-blox-M9-SPG-4.04_InterfaceDescription_UBX-21022436.pdf` | https://content.u-blox.com/sites/default/files/u-blox-M9-SPG-4.04_InterfaceDescription_UBX-21022436.pdf |
| M10 SPG 5.10 | `u-blox-M10-SPG-5.10_InterfaceDescription_UBX-21035062.pdf` | https://content.u-blox.com/sites/default/files/u-blox-M10-SPG-5.10_InterfaceDescription_UBX-21035062.pdf |

## Unicmicro UM324xF and UM3241F (user-saved)

Saved by hand into `Unicmicro/`; each has a gated `.md`. The UM324xF datasheet V1.3 (Apr 2025) was removed: V1.2.2 (Jun 2026) carries its change and later ones.

| File | Document |
|---|---|
| `UM324xF_Datasheet_V1.2.2.pdf` | UM324xF datasheet |
| `UM324xF_User_Manual_V1.9.2.pdf` | UM324xF user manual |
| `UM3241F-RGT6_Datasheet_V1.0.2.pdf` | UM3241F-RGT6 datasheet |
| `UM3247F-LGU6_Datasheet_V1.0.1.pdf` | UM3247F-LGU6 datasheet |
| `UM3241F_UM32417F_User_Manual_V1.0.3.pdf` | UM3241F and UM32417F user manual |

## X32M7 (user-saved)

| File | Document |
|---|---|
| `X32/EN_UM_X32M7_Series_User_Manual_v1.0.0.pdf` | X32M7 series user manual v1.0.0; saved by hand, with a gated `.md` |

## BF component datasheets (flash, barometer, RX radio, rangefinder, GPS, LED)

Fetched with Playwright (Chromium) or `curl`. Mirror hosts are marked; the vendor host is preferred.

| Folder | File | Part | Source |
|---|---|---|---|
| Winbond | `W25N01GV_RevQ.pdf`, `W25M02GV_RevF.pdf` | W25N01GV, W25M02GV | winbond.com |
| Winbond | `W25Q128FV_Apr2013.pdf` | W25Q128FV (Apr 2013) | pjrc.com (mirror; newer rev M exists) |
| Micron | `M25P16_Micron.pdf` | M25P16 | mouser.com (mirror) |
| Micron | `MT29F4G01ABAFD_3V3.pdf` | MT29F4G01ABAFD (4Gb 3.3V SPI NAND) | farnell.com (mirror) |
| Infineon | `FM25V02A_Datasheet.pdf` | FM25V02A | infineon.com |
| Infineon | `DPS310_Datasheet_V1.2.pdf` | DPS310 | mouser.com (mirror) |
| Infineon | `CYRF6936_38-16015_RevL.pdf` | CYRF6936 | mouser.com (mirror) |
| TE | `MS5611-01BA03.pdf` | MS5611 | te.com |
| Bosch | `BMP280_DS001-26.pdf` | BMP280 | bosch-sensortec.com |
| Bosch | `BMP388_DS001-07.pdf` | BMP388 | siliconexpert.com (mirror) |
| Bosch | `BMP581_DS004-11.pdf` | BMP581 | dfrobot.com (mirror) |
| Bosch | `BMP085_DS000-05.pdf` | BMP085 (rev 1.2) | sparkfun.com (mirror; rev 1.3 exists) |
| ST | `LPS22DF_DS13316.pdf` | LPS22DF | st.com |
| Omron | `2SMPB-02B_Datasheet.pdf`, `2SMPB-02B_AppNote.pdf` | 2SMPB-02B | omron.com |
| Semtech | `SX1280_DS_V3.3.pdf` | SX1280 | richardsonrfpd.com (mirror) |
| Semtech | `SX1276_DS_Rev7.pdf` | SX1276/77/78/79 | core-electronics.com.au (mirror) |
| Nordic | `nRF24L01P_PS_v1.0.pdf` | nRF24L01+ | mouser.com (mirror) |
| AMICCOM | `A7105_Datasheet_v1.4.pdf` | A7105 | banggood.com (mirror) |
| Panchip | `XN297L_Datasheet_v5.2.pdf` | XN297L | panchip.com |
| Worldsemi | `WS2811_v2.5.pdf` | WS2811 | world-semi.com |
| Benewake | `TFmini-S_Datasheet.pdf`, `TF-Luna_Datasheet.pdf` | TFmini-S, TF-Luna | benewake.com |
| Elecfreaks | `HC-SR04_Datasheet.pdf` | HC-SR04 | sparkfun.com (mirror) |
| Maxim | `MAX7456_Datasheet.pdf` | MAX7456 | analog.com |
| u-blox | `NEO-M8_DataSheet_UBX-13003366.pdf`, `MAX-M10S_DataSheet_UBX-20035208.pdf` | NEO-M8N, MAX-M10S | u-blox.com |

Not retrieved: MX66UW1G45G (no public datasheet; the sibling MX66U1G45G is public), TOFSense (ftp.nooploop.com unreachable from the author's network), QMP6988 (m5stack host unreachable), CC2500 (aggregator mirrors only), PB04, UPT1, Lidar MT, SmartAudio and Tramp (protocol documents), IR transponders (ARCITimer, ERLT, iLap), SD card specification, current-sensor parts, camera control.

## Also in BF but not searched yet

H757, APM32, GD32, RP2350, ESP32, X32. Say which of these to look up.
