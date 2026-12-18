# u-blox receiver specifications

Public u-blox protocol descriptions used for the EmuFlight GPS work. Converted to markdown with Docling (rules: `datasheets/AGENTS.md`); tables are rebuilt by Docling but layout is not verified, so check a register value against the PDF before relying on it.

| File | Generation |
|---|---|
| `u-blox6_ReceiverDescrProtSpec_GPS.G6-SW-10018.md` | u-blox 6 |
| `u-blox7-V14_ReceiverDescrProtSpec_GPS.G7-SW-12001.md` | u-blox 7 |
| `u-blox8-M8_ReceiverDescrProtSpec_UBX-13003221.md` | u-blox 8 / M8 |
| `u-blox-M9-SPG-4.04_InterfaceDescription_UBX-21022436.md` | M9 |
| `u-blox-M10-SPG-5.10_InterfaceDescription_UBX-21035062.md` | M10 (the receiver on the LIONBEE_V1_DEV bench board) |

Facts read from them (2026-12-12): NAV-POSLLH 28, NAV-STATUS 16, NAV-SOL 52 (not in M9, M10), NAV-VELNED 36 bytes, fixed in every generation. M10: the current configuration is the RAM layer; run-time changes are lost on a power cycle, a hardware reset or a complete controlled software reset; defaults are all six NMEA sentences at rate 1 on UART1 and UBX and NMEA both on for input and output (`CFG-MSGOUT-NMEA_ID_*_UART1`, `CFG-UART1INPROT-*`, `CFG-UART1OUTPROT-*`). `CFG-PM-OPERATEMODE` key `0x20d00001`, default 0 (full power). M8 `UBX-CFG-PMS` is 8 bytes, `powerSetupValue` 0 = full power.
