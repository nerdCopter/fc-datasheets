# fc-datasheets

Markdown conversions of vendor datasheets, reference manuals, user manuals, errata sheets and protocol descriptions for the parts that flight-controller firmware targets: MCUs, IMUs, compasses, barometers, GPS receivers, radios and flash chips.

## Purpose: documents an AI can use

This repository exists so that AI agents and LLM tools can read hardware documentation with less effort and fewer mistakes.

1. A PDF is a poor input for an AI. Its text comes out of a page-layout format: columns interleave, tables lose their cells, footnotes and headers mix into the body, and register maps and pin tables turn into unordered text. Reading a page as an image costs more time and tokens, and the model can misread a digit.
2. A reference manual can run past 1,500 pages. Without a searchable text form, an agent reads whole files or guesses.
3. Markdown with real tables can be searched (`rg`, `grep`), read by line range and cited by exact text. Reading one register table needs a few lines, not a whole manual.
4. Every file was checked against the PDF text layer. No word or number of the PDF text layer is missing from the Markdown (see "What the numbers mean"). That catches silent drops. It does not prove table layout or figure content.

Treat a converted file as a fast index into the PDF, not as the final authority. Check a register address, a pin assignment, a timing or an electrical limit against the source PDF before you rely on it.

## Copyright and takedown

The documents are the property of their vendors. This repository is an unofficial conversion for technical reference. No vendor reviewed, endorsed or is affiliated with it. The source PDFs are not included; [`DATASHEET-LIST.md`](DATASHEET-LIST.md) links to the vendor download pages.

A rights holder who wants a file removed can open an issue in this repository, or file a notice through GitHub. The file will be removed promptly. See [`NOTICE.md`](NOTICE.md). The scripts and the hand-written documentation are dedicated to the public domain under the Unlicense ([`LICENSE`](LICENSE)); the converted text is not.

## Layout

```
<vendor>/<name>.md               converted Markdown
<vendor>/<name>.pdf              source document (not in this repository)
<vendor>/<name>_artifacts/       figure images (PNG) that the Markdown links to (not in this repository)
tools/                           conversion, gating and report scripts
AGENTS.md                        how to convert a document end to end
CONVERSION-STATUS.md             per-document recall table from the gate
CONVERSION-REPORT.txt            per-document pages, recall, figure and OCR counts
DATASHEET-LIST.md                where each document came from, and what is not retrieved
```

## Using it with an AI tool

1. Clone the repository and point the agent at the folder.
2. Search by part number or register name: `rg -n -i "TIM_CCMR1" ST/`.
3. Read only the lines you need. Large files are up to 18 MB; never load a whole manual.
4. Open the source PDF to confirm a value that matters. Find the PDF from `DATASHEET-LIST.md`.

## How the files were made

The conversions are made with [Docling](https://github.com/docling-project/docling), as a cascade from the cheapest method to the slowest: the Docling standard pipeline first, then the Granite-Docling v2 500M and 2B vision-language models for what the first method cannot pass. A result that already passes the gates is kept, and a PDF text-layer pass and count patch bring every file to 100% word and number recall. The "Method" column below says which one made each file. [`AGENTS.md`](AGENTS.md) is the step-by-step procedure, and `tools/` holds the scripts, so you can add a document or redo one.

## What a converted file contains

1. The body: headings, paragraphs and tables from Docling (layout model and table-structure model). Figures appear as image links.
2. `## Source notes`: how the file was produced.
3. `### Supplement page N`: text-layer lines of page N that the body lacks (headers, figure labels, table cells Docling dropped). Plain text blocks.
4. `### OCR page N`: text read by OCR from pages that have no text layer.
5. `## Count supplement`: text-layer lines added so that every word and number occurs at least as often as in the PDF.

## What the numbers mean

- **Text recall** is the count-aware recall of the PDF text layer against the Markdown, by `tools/mgate.py`: each word and number counted by occurrence, with page headers and footers excluded. 100% means no word or number of the text layer is missing from the Markdown.
- It does **not** prove table layout, reading order, heading levels or the content of figures. Check a register value, a pin or a timing limit against the PDF before relying on it.
- **Figure images** are the pictures that Docling's layout model found (block diagrams, pin diagrams, charts, waveforms, logos), saved as PNG crops. Most are vector drawings in the PDF, not embedded bitmaps; for example one 162-page datasheet has 7 embedded bitmaps and 211 detected pictures. Their pixels are not converted to text. Text that is in the PDF text layer (labels) is in the Markdown; text that exists only as pixels is not.
- **Scanned PDF** (`Worldsemi/WS2811_v2.5.pdf`, 9 image-only pages): no text layer exists, so recall cannot be measured. Two independent readers, Granite-Docling and the `glm-ocr` model, agree on 97% of the words; the differences are subscript and symbol formatting (for example `VDD` against `V DD`).
- **OCR pages** are pages with no text layer, read by a local OCR model. OCR accuracy is not measured.

## Not in this repository

The source PDFs and the figure PNGs are not published: they are large (about 2 GB in total) and are vendor documents. The image links in the Markdown files (`![Image](<name>_artifacts/...)`) therefore do not resolve in a clone. The text is complete without them. To restore the figures, download the PDF and convert it again with `tools/`.

## Contents

Generated by `tools/make_readme.py`; do not edit by hand.

<!-- BEGIN GENERATED (tools/make_readme.py) -->

**135 documents, 49,226 pages, 56,123 figure images, 18 image-only pages read by OCR.**
Documents at 100% count-aware text recall: 134 of 135. Converted by Granite-Docling v2 500M: 58.

### Final status

| Measure | Documents | Share |
|---|---|---|
| Converted (a Markdown file exists) | 135 of 135 | 100% |
| Text recall 100% (count-aware gate) | 134 of 135 | 99.3% |
| Scanned PDF, no text layer (recall not measurable) | 1 of 135 | 0.7% |
| Made by Granite-Docling v2 500M | 58 of 135 | 43.0% |
| Made by the Docling standard pipeline | 77 of 135 | 57.0% |

Pages by method: Docling standard 46,679 pages (94.8%), Granite-Docling v2 500M 2,547 pages (5.2%).

### Not at 100%

| Vendor | Source PDF | Recall | Markdown |
|---|---|---|---|
| Worldsemi | `WS2811_v2.5.pdf` | n/a | `WS2811_v2.5.md` |

All other 134 documents are at 100% recall; the full table below lists each source PDF and its Markdown file.

### By vendor

| Vendor | Documents | Pages | Figure images | OCR pages |
|---|---|---|---|---|
| AKM | 1 | 34 | 31 | 0 |
| AMICCOM | 1 | 89 | 158 | 0 |
| Artery | 5 | 928 | 1,337 | 0 |
| Benewake | 2 | 6 | 9 | 0 |
| Bosch | 9 | 1,081 | 496 | 0 |
| Elecfreaks | 1 | 3 | 4 | 0 |
| Espressif | 4 | 1,808 | 1,430 | 0 |
| Geehy | 1 | 106 | 143 | 1 |
| GigaDevice | 2 | 291 | 345 | 0 |
| Honeywell | 1 | 20 | 15 | 0 |
| Infineon | 3 | 98 | 177 | 0 |
| InvenSense | 16 | 1,478 | 2,423 | 0 |
| Isentek | 1 | 13 | 20 | 0 |
| Maxim | 1 | 44 | 44 | 0 |
| Memsic | 1 | 18 | 11 | 0 |
| Micron | 2 | 125 | 214 | 0 |
| Nooploop | 3 | 47 | 116 | 0 |
| Nordic | 1 | 79 | 120 | 0 |
| Omron | 2 | 84 | 54 | 0 |
| Panchip | 1 | 49 | 70 | 0 |
| QST | 4 | 91 | 148 | 1 |
| RaspberryPi | 1 | 1,371 | 163 | 0 |
| Richwave | 1 | 12 | 11 | 0 |
| Semtech | 2 | 294 | 235 | 0 |
| SPRacing | 1 | 19 | 3 | 0 |
| ST | 48 | 34,323 | 44,594 | 5 |
| TE | 1 | 22 | 32 | 0 |
| TI | 1 | 99 | 141 | 0 |
| u-blox | 7 | 1,389 | 1,984 | 1 |
| Unicmicro | 5 | 2,403 | 390 | 0 |
| WCH | 1 | 148 | 61 | 0 |
| Winbond | 3 | 244 | 457 | 0 |
| Worldsemi | 1 | 9 | 20 | 9 |
| X32 | 1 | 2,401 | 667 | 1 |

### Every document (not at 100% first)

| Vendor | Source PDF | Pages | Text recall | Figure images | OCR pages | Method | Markdown |
|---|---|---|---|---|---|---|---|
| Worldsemi | `WS2811_v2.5.pdf` | 9 | n/a | 20 | 9 | Granite-Docling v2 500M | `WS2811_v2.5.md` |
| AKM | `AK8975_MS1187.pdf` | 34 | 100.00% | 31 | 0 | Granite-Docling v2 500M | `AK8975_MS1187.md` |
| AMICCOM | `A7105_Datasheet_v1.4.pdf` | 89 | 100.00% | 158 | 0 | Granite-Docling v2 500M | `A7105_Datasheet_v1.4.md` |
| Artery | `AN0128_AT32F435_437_Get_started_guide_V2.0.5_EN.pdf` | 29 | 100.00% | 64 | 0 | Docling standard | `AN0128_AT32F435_437_Get_started_guide_V2.0.5_EN.md` |
| Artery | `DS_AT32F435_437_V2.30_EN.pdf` | 124 | 100.00% | 191 | 0 | Docling standard | `DS_AT32F435_437_V2.30_EN.md` |
| Artery | `ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN.pdf` | 31 | 100.00% | 32 | 0 | Granite-Docling v2 500M | `ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN.md` |
| Artery | `MG0018_Migrating_from_AT32F403A_407_to_AT32F435_437_EN_V2.0.3.pdf` | 21 | 100.00% | 19 | 0 | Granite-Docling v2 500M | `MG0018_Migrating_from_AT32F403A_407_to_AT32F435_437_EN_V2.0.3.md` |
| Artery | `RM_AT32F435_437_V2.09_EN.pdf` | 723 | 100.00% | 1031 | 0 | Docling standard | `RM_AT32F435_437_V2.09_EN.md` |
| Benewake | `TF-Luna_Datasheet.pdf` | 3 | 100.00% | 4 | 0 | Granite-Docling v2 500M | `TF-Luna_Datasheet.md` |
| Benewake | `TFmini-S_Datasheet.pdf` | 3 | 100.00% | 5 | 0 | Granite-Docling v2 500M | `TFmini-S_Datasheet.md` |
| Bosch | `BMI160_DS000-09.pdf` | 114 | 100.00% | 161 | 0 | Docling standard | `BMI160_DS000-09.md` |
| Bosch | `BMI270_DS000_rev1.5.pdf` | 150 | 100.00% | 61 | 0 | Docling standard | `BMI270_DS000_rev1.5.md` |
| Bosch | `BMI323_DS000.pdf` | 253 | 100.00% | 57 | 0 | Docling standard | `BMI323_DS000.md` |
| Bosch | `BMI423_DS000.pdf` | 291 | 100.00% | 58 | 0 | Docling standard | `BMI423_DS000.md` |
| Bosch | `BMM350_DS001-27.pdf` | 63 | 100.00% | 23 | 0 | Granite-Docling v2 500M | `BMM350_DS001-27.md` |
| Bosch | `BMP085_DS000-05.pdf` | 27 | 100.00% | 43 | 0 | Granite-Docling v2 500M | `BMP085_DS000-05.md` |
| Bosch | `BMP280_DS001-26.pdf` | 49 | 100.00% | 23 | 0 | Granite-Docling v2 500M | `BMP280_DS001-26.md` |
| Bosch | `BMP388_DS001-07.pdf` | 59 | 100.00% | 34 | 0 | Granite-Docling v2 500M | `BMP388_DS001-07.md` |
| Bosch | `BMP581_DS004-11.pdf` | 75 | 100.00% | 36 | 0 | Granite-Docling v2 500M | `BMP581_DS004-11.md` |
| Elecfreaks | `HC-SR04_Datasheet.pdf` | 3 | 100.00% | 4 | 0 | Granite-Docling v2 500M | `HC-SR04_Datasheet.md` |
| Espressif | `ESP32-C5_datasheet.pdf` | 96 | 100.00% | 15 | 0 | Docling standard | `ESP32-C5_datasheet.md` |
| Espressif | `ESP32-P4_v1.3_datasheet.pdf` | 94 | 100.00% | 17 | 0 | Docling standard | `ESP32-P4_v1.3_datasheet.md` |
| Espressif | `ESP32-S3_datasheet.pdf` | 87 | 100.00% | 15 | 0 | Granite-Docling v2 500M | `ESP32-S3_datasheet.md` |
| Espressif | `ESP32-S3_TRM.pdf` | 1531 | 100.00% | 1383 | 0 | Docling standard | `ESP32-S3_TRM.md` |
| Geehy | `APM32F405_407_V1.4.pdf` | 106 | 100.00% | 143 | 1 | Docling standard | `APM32F405_407_V1.4.md` |
| GigaDevice | `GD32F405xx_Datasheet_Rev2.9.pdf` | 112 | 100.00% | 135 | 0 | Granite-Docling v2 500M | `GD32F405xx_Datasheet_Rev2.9.md` |
| GigaDevice | `GD32H737xx_Datasheet_Rev2.1.pdf` | 179 | 100.00% | 210 | 0 | Docling standard | `GD32H737xx_Datasheet_Rev2.1.md` |
| Honeywell | `HMC5883L.pdf` | 20 | 100.00% | 15 | 0 | Granite-Docling v2 500M | `HMC5883L.md` |
| Infineon | `CYRF6936_38-16015_RevL.pdf` | 31 | 100.00% | 70 | 0 | Granite-Docling v2 500M | `CYRF6936_38-16015_RevL.md` |
| Infineon | `DPS310_Datasheet_V1.2.pdf` | 42 | 100.00% | 56 | 0 | Granite-Docling v2 500M | `DPS310_Datasheet_V1.2.md` |
| Infineon | `FM25V02A_Datasheet.pdf` | 25 | 100.00% | 51 | 0 | Granite-Docling v2 500M | `FM25V02A_Datasheet.md` |
| InvenSense | `DS-000577_ICM-45686.pdf` | 200 | 100.00% | 349 | 0 | Docling standard | `DS-000577_ICM-45686.md` |
| InvenSense | `ICM-20602_DS-000176.pdf` | 58 | 100.00% | 77 | 0 | Granite-Docling v2 500M | `ICM-20602_DS-000176.md` |
| InvenSense | `ICM-20608-G_DS-000081.pdf` | 35 | 100.00% | 51 | 0 | Granite-Docling v2 500M | `ICM-20608-G_DS-000081.md` |
| InvenSense | `ICM-20649_DS-000192.pdf` | 89 | 100.00% | 106 | 0 | Granite-Docling v2 500M | `ICM-20649_DS-000192.md` |
| InvenSense | `ICM-20689_DS-000143.pdf` | 60 | 100.00% | 109 | 0 | Docling standard | `ICM-20689_DS-000143.md` |
| InvenSense | `ICM-40609-D_DS-000330.pdf` | 86 | 100.00% | 140 | 0 | Docling standard | `ICM-40609-D_DS-000330.md` |
| InvenSense | `ICM-42605_DS-000292.pdf` | 106 | 100.00% | 175 | 0 | Docling standard | `ICM-42605_DS-000292.md` |
| InvenSense | `ICM-42686-P_DS-000639.pdf` | 110 | 100.00% | 183 | 0 | Docling standard | `ICM-42686-P_DS-000639.md` |
| InvenSense | `ICM-42688-P_PB-000072.pdf` | 110 | 100.00% | 177 | 0 | Docling standard | `ICM-42688-P_PB-000072.md` |
| InvenSense | `ICM-45605_DS-000576.pdf` | 191 | 100.00% | 330 | 0 | Docling standard | `ICM-45605_DS-000576.md` |
| InvenSense | `IIM-42652_DS-000440.pdf` | 120 | 100.00% | 205 | 0 | Docling standard | `IIM-42652_DS-000440.md` |
| InvenSense | `IIM-42653_DS.pdf` | 131 | 100.00% | 268 | 0 | Docling standard | `IIM-42653_DS.md` |
| InvenSense | `MPU-6500_PS.pdf` | 40 | 100.00% | 56 | 0 | Granite-Docling v2 500M | `MPU-6500_PS.md` |
| InvenSense | `MPU-6500_RM.pdf` | 47 | 100.00% | 48 | 0 | Granite-Docling v2 500M | `MPU-6500_RM.md` |
| InvenSense | `MPU-9250_PS.pdf` | 43 | 100.00% | 60 | 0 | Granite-Docling v2 500M | `MPU-9250_PS.md` |
| InvenSense | `ps-mpu-6000a-00-mpu-6000-and-mpu-6050-datasheet-v3.4.pdf` | 52 | 100.00% | 89 | 0 | Docling standard | `ps-mpu-6000a-00-mpu-6000-and-mpu-6050-datasheet-v3.4.md` |
| Isentek | `IST8310_V1.8.pdf` | 13 | 100.00% | 20 | 0 | Granite-Docling v2 500M | `IST8310_V1.8.md` |
| Maxim | `MAX7456_Datasheet.pdf` | 44 | 100.00% | 44 | 0 | Granite-Docling v2 500M | `MAX7456_Datasheet.md` |
| Memsic | `MMC5603NJ_RevB.pdf` | 18 | 100.00% | 11 | 0 | Granite-Docling v2 500M | `MMC5603NJ_RevB.md` |
| Micron | `M25P16_Micron.pdf` | 63 | 100.00% | 104 | 0 | Granite-Docling v2 500M | `M25P16_Micron.md` |
| Micron | `MT29F4G01ABAFD_3V3.pdf` | 62 | 100.00% | 110 | 0 | Granite-Docling v2 500M | `MT29F4G01ABAFD_3V3.md` |
| Nooploop | `TOFSense-F_Datasheet_V2.0_en.pdf` | 16 | 100.00% | 44 | 0 | Granite-Docling v2 500M | `TOFSense-F_Datasheet_V2.0_en.md` |
| Nooploop | `TOFSense-M_Datasheet_V3.0_en.pdf` | 15 | 100.00% | 35 | 0 | Granite-Docling v2 500M | `TOFSense-M_Datasheet_V3.0_en.md` |
| Nooploop | `TOFSense_Datasheet_V3.0_en.pdf` | 16 | 100.00% | 37 | 0 | Granite-Docling v2 500M | `TOFSense_Datasheet_V3.0_en.md` |
| Nordic | `nRF24L01P_PS_v1.0.pdf` | 79 | 100.00% | 120 | 0 | Granite-Docling v2 500M | `nRF24L01P_PS_v1.0.md` |
| Omron | `2SMPB-02B_AppNote.pdf` | 62 | 100.00% | 26 | 0 | Granite-Docling v2 500M | `2SMPB-02B_AppNote.md` |
| Omron | `2SMPB-02B_Datasheet.pdf` | 22 | 100.00% | 28 | 0 | Granite-Docling v2 500M | `2SMPB-02B_Datasheet.md` |
| Panchip | `XN297L_Datasheet_v5.2.pdf` | 49 | 100.00% | 70 | 0 | Granite-Docling v2 500M | `XN297L_Datasheet_v5.2.md` |
| QST | `GY-271-module-QMC5883L-de.pdf` | 27 | 100.00% | 45 | 1 | Docling standard | `GY-271-module-QMC5883L-de.md` |
| QST | `QMC5883L-Datasheet-QST-1.0.pdf` | 19 | 100.00% | 19 | 0 | Granite-Docling v2 500M | `QMC5883L-Datasheet-QST-1.0.md` |
| QST | `QMC5883P_Datasheet_RevE.pdf` | 18 | 100.00% | 31 | 0 | Granite-Docling v2 500M | `QMC5883P_Datasheet_RevE.md` |
| QST | `QMP6988_Datasheet.pdf` | 27 | 100.00% | 53 | 0 | Granite-Docling v2 500M | `QMP6988_Datasheet.md` |
| RaspberryPi | `RP2350_datasheet.pdf` | 1371 | 100.00% | 163 | 0 | Docling standard | `RP2350_datasheet.md` |
| Richwave | `RTC6705.PDF` | 12 | 100.00% | 11 | 0 | Granite-Docling v2 500M | `RTC6705.md` |
| Semtech | `SX1276_DS_Rev7.pdf` | 132 | 100.00% | 193 | 0 | Granite-Docling v2 500M | `SX1276_DS_Rev7.md` |
| Semtech | `SX1280_DS_V3.3.pdf` | 162 | 100.00% | 42 | 0 | Granite-Docling v2 500M | `SX1280_DS_V3.3.md` |
| SPRacing | `SPRacingH7RF-Manual-latest.pdf` | 19 | 100.00% | 3 | 0 | Granite-Docling v2 500M | `SPRacingH7RF-Manual-latest.md` |
| ST | `dm00031020-stm32f405415-stm32f407417-stm32f427437-and-stm32f429439-advanced-arm-based-32-bit-mcus-stmicroelectronics.pdf` | 1741 | 100.00% | 2287 | 0 | Docling standard | `dm00031020-stm32f405415-stm32f407417-stm32f427437-and-stm32f429439-advanced-arm-based-32-bit-mcus-stmicroelectronics.md` |
| ST | `dm00037591-stm32f405407xx-and-stm32f415417xx-device-limitations-stmicroelectronics.pdf` | 45 | 100.00% | 47 | 0 | Docling standard | `dm00037591-stm32f405407xx-and-stm32f415417xx-device-limitations-stmicroelectronics.md` |
| ST | `dm00137034-stm32f411xc-and-stm32f411xe-device-limitations-stmicroelectronics.pdf` | 33 | 100.00% | 35 | 0 | Docling standard | `dm00137034-stm32f411xc-and-stm32f411xe-device-limitations-stmicroelectronics.md` |
| ST | `dm00155929.pdf` | 41 | 100.00% | 44 | 0 | Docling standard | `dm00155929.md` |
| ST | `dm00257543-stm32f76xxx-and-stm32f77xxx-device-limitations-stmicroelectronics.pdf` | 37 | 100.00% | 39 | 0 | Granite-Docling v2 500M | `dm00257543-stm32f76xxx-and-stm32f77xxx-device-limitations-stmicroelectronics.md` |
| ST | `dm00314099.pdf` | 3329 | 100.00% | 4219 | 0 | Docling standard | `dm00314099.md` |
| ST | `dm00355726-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 2140 | 100.00% | 2830 | 1 | Docling standard | `dm00355726-stm32g4-series-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `dm00609692-migration-from-revy-to-revv-for-stm32h743753-and-stm32h750-value-line-microcontrollers-stmicroelectronics.pdf` | 16 | 100.00% | 17 | 0 | Granite-Docling v2 500M | `dm00609692-migration-from-revy-to-revv-for-stm32h743753-and-stm32h750-value-line-microcontrollers-stmicroelectronics.md` |
| ST | `DS_stm32c562ke.pdf` | 133 | 100.00% | 196 | 0 | Docling standard | `DS_stm32c562ke.md` |
| ST | `DS_stm32c591cg.pdf` | 144 | 100.00% | 212 | 0 | Docling standard | `DS_stm32c591cg.md` |
| ST | `DS_stm32c5a3zg.pdf` | 149 | 100.00% | 219 | 0 | Docling standard | `DS_stm32c5a3zg.md` |
| ST | `DS_stm32f303vc.pdf` | 149 | 100.00% | 203 | 0 | Docling standard | `DS_stm32f303vc.md` |
| ST | `DS_stm32f405rg.pdf` | 206 | 100.00% | 300 | 0 | Docling standard | `DS_stm32f405rg.md` |
| ST | `DS_stm32f411ce.pdf` | 151 | 100.00% | 215 | 0 | Docling standard | `DS_stm32f411ce.md` |
| ST | `DS_stm32f446mc.pdf` | 197 | 100.00% | 284 | 0 | Docling standard | `DS_stm32f446mc.md` |
| ST | `DS_stm32f722ic.pdf` | 231 | 100.00% | 326 | 0 | Docling standard | `DS_stm32f722ic.md` |
| ST | `DS_stm32f745ie.pdf` | 230 | 100.00% | 328 | 0 | Docling standard | `DS_stm32f745ie.md` |
| ST | `DS_stm32f765bg.pdf` | 256 | 100.00% | 356 | 0 | Docling standard | `DS_stm32f765bg.md` |
| ST | `DS_stm32g474cb.pdf` | 236 | 100.00% | 320 | 0 | Docling standard | `DS_stm32g474cb.md` |
| ST | `DS_stm32h562ag.pdf` | 277 | 100.00% | 374 | 0 | Docling standard | `DS_stm32h562ag.md` |
| ST | `DS_stm32h743vi.pdf` | 357 | 100.00% | 486 | 0 | Docling standard | `DS_stm32h743vi.md` |
| ST | `DS_stm32n657a0.pdf` | 267 | 100.00% | 339 | 0 | Docling standard | `DS_stm32n657a0.md` |
| ST | `es0290-stm32f74xxx-and-stm32f75xxx-device-limitations-stmicroelectronics.pdf` | 28 | 100.00% | 27 | 0 | Granite-Docling v2 500M | `es0290-stm32f74xxx-and-stm32f75xxx-device-limitations-stmicroelectronics.md` |
| ST | `es0360-stm32f72xxx-and-stm32f73xxx-device-limitations-stmicroelectronics.pdf` | 23 | 100.00% | 22 | 0 | Granite-Docling v2 500M | `es0360-stm32f72xxx-and-stm32f73xxx-device-limitations-stmicroelectronics.md` |
| ST | `es0392-stm32h742xig-stm32h743xig-stm32h750xb-stm32h753xi-device-errata-stmicroelectronics.pdf` | 75 | 100.00% | 80 | 0 | Docling standard | `es0392-stm32h742xig-stm32h743xig-stm32h750xb-stm32h753xi-device-errata-stmicroelectronics.md` |
| ST | `es0430-stm32g471xx473xx474xx483xx484xx-device-errata-stmicroelectronics.pdf` | 39 | 100.00% | 41 | 0 | Docling standard | `es0430-stm32g471xx473xx474xx483xx484xx-device-errata-stmicroelectronics.md` |
| ST | `es0491-stm32h72xx73xx-device-errata-stmicroelectronics.pdf` | 47 | 100.00% | 49 | 0 | Docling standard | `es0491-stm32h72xx73xx-device-errata-stmicroelectronics.md` |
| ST | `es0620-stm32n6xxxx-device-errata-stmicroelectronics.pdf` | 38 | 100.00% | 41 | 0 | Docling standard | `es0620-stm32n6xxxx-device-errata-stmicroelectronics.md` |
| ST | `es0661-stm32c551xx552xx562xx-device-errata-stmicroelectronics.pdf` | 15 | 100.00% | 15 | 0 | Granite-Docling v2 500M | `es0661-stm32c551xx552xx562xx-device-errata-stmicroelectronics.md` |
| ST | `es0677-stm32c5a3xg-stm32c593xx-and-stm32c591xx-device-errata-stmicroelectronics.pdf` | 17 | 100.00% | 17 | 0 | Granite-Docling v2 500M | `es0677-stm32c5a3xg-stm32c593xx-and-stm32c591xx-device-errata-stmicroelectronics.md` |
| ST | `L3GD20.pdf` | 44 | 100.00% | 68 | 1 | Docling standard | `L3GD20.md` |
| ST | `LIS2MDL.pdf` | 36 | 100.00% | 67 | 0 | Docling standard | `LIS2MDL.md` |
| ST | `LIS3MDL.pdf` | 32 | 100.00% | 59 | 0 | Docling standard | `LIS3MDL.md` |
| ST | `LPS22DF_DS13316.pdf` | 53 | 100.00% | 89 | 0 | Granite-Docling v2 500M | `LPS22DF_DS13316.md` |
| ST | `LSM6DSK320X.pdf` | 210 | 100.00% | 271 | 0 | Docling standard | `LSM6DSK320X.md` |
| ST | `LSM6DSO_DS12140.pdf` | 162 | 100.00% | 211 | 1 | Docling standard | `LSM6DSO_DS12140.md` |
| ST | `LSM6DSV16X_DS13510.pdf` | 198 | 100.00% | 255 | 0 | Docling standard | `LSM6DSV16X_DS13510.md` |
| ST | `LSM6DSV32X.pdf` | 198 | 100.00% | 254 | 0 | Docling standard | `LSM6DSV32X.md` |
| ST | `rm0316-stm32f303xbcde-stm32f303x68-stm32f328x8-stm32f358xc-stm32f398xe-advanced-armbased-mcus-stmicroelectronics.pdf` | 1148 | 100.00% | 1566 | 0 | Docling standard | `rm0316-stm32f303xbcde-stm32f303x68-stm32f328x8-stm32f358xc-stm32f398xe-advanced-armbased-mcus-stmicroelectronics.md` |
| ST | `rm0383-stm32f411xce-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 842 | 100.00% | 1129 | 0 | Docling standard | `rm0383-stm32f411xce-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0385-stm32f75xxx-and-stm32f74xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 1713 | 100.00% | 2263 | 0 | Docling standard | `rm0385-stm32f75xxx-and-stm32f74xxx-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0390-stm32f446xx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 1321 | 100.00% | 1771 | 0 | Docling standard | `rm0390-stm32f446xx-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0410-stm32f76xxx-and-stm32f77xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 1942 | 100.00% | 2542 | 0 | Docling standard | `rm0410-stm32f76xxx-and-stm32f77xxx-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0431-stm32f72xxx-and-stm32f73xxx-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 1413 | 100.00% | 1895 | 0 | Docling standard | `rm0431-stm32f72xxx-and-stm32f73xxx-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0468-stm32h723733-stm32h725735-and-stm32h730-value-line-advanced-armbased-32bit-mcus-stmicroelectronics.pdf` | 3357 | 100.00% | 4265 | 0 | Docling standard | `rm0468-stm32h723733-stm32h725735-and-stm32h730-value-line-advanced-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0481-stm32h523533xx-stm32h543553xx-stm32h562xx-and-stm32h563573xx-armbased-32bit-mcus-stmicroelectronics.pdf` | 3766 | 100.00% | 4791 | 1 | Docling standard | `rm0481-stm32h523533xx-stm32h543553xx-stm32h562xx-and-stm32h563573xx-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0486-stm32n6x5x7xx-armbased-32bit-mcus-stmicroelectronics.pdf` | 4669 | 100.00% | 5807 | 0 | Docling standard | `rm0486-stm32n6x5x7xx-armbased-32bit-mcus-stmicroelectronics.md` |
| ST | `rm0522-stm32c5-series-armbased-32bit-mcus-stmicroelectronics.pdf` | 2572 | 100.00% | 3323 | 1 | Docling standard | `rm0522-stm32c5-series-armbased-32bit-mcus-stmicroelectronics.md` |
| TE | `MS5611-01BA03.pdf` | 22 | 100.00% | 32 | 0 | Granite-Docling v2 500M | `MS5611-01BA03.md` |
| TI | `CC2500_SWRS040.pdf` | 99 | 100.00% | 141 | 0 | Granite-Docling v2 500M | `CC2500_SWRS040.md` |
| u-blox | `MAX-M10S_DataSheet_UBX-20035208.pdf` | 24 | 100.00% | 47 | 0 | Granite-Docling v2 500M | `MAX-M10S_DataSheet_UBX-20035208.md` |
| u-blox | `NEO-M8_DataSheet_UBX-13003366.pdf` | 26 | 100.00% | 69 | 0 | Granite-Docling v2 500M | `NEO-M8_DataSheet_UBX-13003366.md` |
| u-blox | `u-blox-M10-SPG-5.10_InterfaceDescription_UBX-21035062.pdf` | 176 | 100.00% | 188 | 0 | Docling standard | `u-blox-M10-SPG-5.10_InterfaceDescription_UBX-21035062.md` |
| u-blox | `u-blox-M9-SPG-4.04_InterfaceDescription_UBX-21022436.pdf` | 259 | 100.00% | 271 | 0 | Docling standard | `u-blox-M9-SPG-4.04_InterfaceDescription_UBX-21022436.md` |
| u-blox | `u-blox6_ReceiverDescrProtSpec_GPS.G6-SW-10018.pdf` | 222 | 100.00% | 347 | 0 | Docling standard | `u-blox6_ReceiverDescrProtSpec_GPS.G6-SW-10018.md` |
| u-blox | `u-blox7-V14_ReceiverDescrProtSpec_GPS.G7-SW-12001.pdf` | 207 | 100.00% | 319 | 1 | Docling standard | `u-blox7-V14_ReceiverDescrProtSpec_GPS.G7-SW-12001.md` |
| u-blox | `u-blox8-M8_ReceiverDescrProtSpec_UBX-13003221.pdf` | 475 | 100.00% | 743 | 0 | Docling standard | `u-blox8-M8_ReceiverDescrProtSpec_UBX-13003221.md` |
| Unicmicro | `UM3241F-RGT6_Datasheet_V1.0.2.pdf` | 82 | 100.00% | 8 | 0 | Docling standard | `UM3241F-RGT6_Datasheet_V1.0.2.md` |
| Unicmicro | `UM3241F_UM32417F_User_Manual_V1.0.3.pdf` | 1077 | 100.00% | 181 | 0 | Docling standard | `UM3241F_UM32417F_User_Manual_V1.0.3.md` |
| Unicmicro | `UM3247F-LGU6_Datasheet_V1.0.1.pdf` | 78 | 100.00% | 8 | 0 | Docling standard | `UM3247F-LGU6_Datasheet_V1.0.1.md` |
| Unicmicro | `UM324xF_Datasheet_V1.2.2.pdf` | 82 | 100.00% | 11 | 0 | Docling standard | `UM324xF_Datasheet_V1.2.2.md` |
| Unicmicro | `UM324xF_User_Manual_V1.9.2.pdf` | 1084 | 100.00% | 182 | 0 | Docling standard | `UM324xF_User_Manual_V1.9.2.md` |
| WCH | `CH32H417DS0_V1.9.pdf` | 148 | 100.00% | 61 | 0 | Docling standard | `CH32H417DS0_V1.9.md` |
| Winbond | `W25M02GV_RevF.pdf` | 71 | 100.00% | 130 | 0 | Granite-Docling v2 500M | `W25M02GV_RevF.md` |
| Winbond | `W25N01GV_RevQ.pdf` | 73 | 100.00% | 133 | 0 | Granite-Docling v2 500M | `W25N01GV_RevQ.md` |
| Winbond | `W25Q128FV_Apr2013.pdf` | 100 | 100.00% | 194 | 0 | Granite-Docling v2 500M | `W25Q128FV_Apr2013.md` |
| X32 | `EN_UM_X32M7_Series_User_Manual_v1.0.0.pdf` | 2401 | 100.00% | 667 | 1 | Docling standard | `EN_UM_X32M7_Series_User_Manual_v1.0.0.md` |

<!-- END GENERATED -->
