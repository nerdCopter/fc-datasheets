![figure](TFmini-S_Datasheet_artifacts/p1_pic1.png)

Logo

TFmini-S LiDAR

PD-TFmini-S-Datasheet-A01

## TFmini-S LiDAR

TFmini-S is a single-point ranging LiDAR based on TFmini upgrade. The blind zone is shortened to 10cm, the outdoor performance and accuracy of different reflectivity are improved, it can achieve stable, accuracy, sensitive and high frequency range detection.

## Main Features

- Small size
- Light weight
- Low power consumption
- High frame rate(up to 1000Hz)

## Main application scenarios

- Pedestrian detection
- Vehicle detection
- Intelligent barrier gate
- Altimeter

![figure](TFmini-S_Datasheet_artifacts/p1_pic2.png)

Other

## SPECIFICATIONS

| Parameters   | Parameters               | Typical Value                                                                                                       |
|--------------|--------------------------|---------------------------------------------------------------------------------------------------------------------|
| Product      | Operating Range          | 0.1m~12m@90%Reflectivity 0.1~7m@10% Reflectivity 0.1m~12m@90%Reflectivity (70Klux) 0.1~7m@10% Reflectivity (70Klux) |
| Product      | Accuracy                 | ±6cm@ (0.1-6m) ±1%@ (6m-12m)                                                                                        |
| Product      | Distance resolution      | 1cm                                                                                                                 |
| Product      | Frame rate               | 1-1000Hz (default 100Hz)                                                                                            |
| Product      | Ambient light resistance | 70Klux                                                                                                              |
| Product      | Protection Level         | /                                                                                                                   |
| Product      | Operation temperature    | 0°C~60°C                                                                                                            |
| Optical      | Photobiological safety   | Class 1 (EN60825)                                                                                                   |

![figure](TFmini-S_Datasheet_artifacts/p2_pic1.png)

Logo

| Parameters              | Parameters              | Typical Value          |
|-------------------------|-------------------------|------------------------|
| parameters              | Central wavelength      | 850nm                  |
| parameters              | Light source            | VCSEL                  |
| parameters              | FoV                     | 2°                     |
| Electrical parameters   | Supply voltage          | 5V±0.1V                |
| Electrical parameters   | Average current         | ≤140mA                 |
| Electrical parameters   | Power consumption       | ≤0.7W                  |
| Electrical parameters   | Peak current            | 200mA                  |
| Electrical parameters   | Communication level     | LVTTL (3.3V)           |
| Electrical parameters   | Communication interface | UART, I2C, I/O         |
| Others                  | Dimension               | 42mm*15mm*16mm(L*W/*H) |
| Others                  | Housing                 | PC/ABS                 |
| Others                  | Storage temperature     | -20°C~75°C             |
| Others                  | Weight                  | 5g±0.3g                |
| Others                  | Cable length            | 10cm                   |
| Communication interface | UART                    | UART                   |
| Communication interface | Default baud rate       | 115200 (adjustable)    |
| Communication interface | Data bit                | 8                      |
| Communication interface | Stop bit                | 1                      |
| Communication interface | Parity                  | None                   |
| Dimensions              | 92°                     | 92°                    |

![figure](TFmini-S_Datasheet_artifacts/p2_pic2.png)

Cad drawing

![figure](TFmini-S_Datasheet_artifacts/p3_pic1.png)

Logo

| Parameters - Configurable Parameters   | Parameters - Communication interface - Frame rate - Baud rate - Reset of default   | Parameters - UART - Description - UART,I2C and I/O - Adjustable, 1-1000Hz - Adjustable, 9600-92110 - Reset all the settings to default   | Typical Value - UART - Default setting - UART - 100Hz - 115200bps - /   | Typical Value - I2C - Description - UART,I2C and I/O - Adjustable, 1-100Hz - Fast mode (400kbps) - Reset all the settings to default   | Typical Value - I2C - Default setting - I2C - /   |
|----------------------------------------|------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------|

PS: Refer to user manual for more information

1.Accuracy was calculated based on a standard white board with 90% reflectivity in indoor condition(25°C), changes in conditions may cause errors to increase

2.This is a theoretical reference value, there is a certain deviation in the actual angle value.
---

## Source notes
- Source: `Benewake/TFmini-S_Datasheet.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `TFmini-S_Datasheet_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
©2024Benewake(Beijing)Co.,Ltd · Allrightsreserved · Subjecttochangewithoutnotice
~~~~

### Supplement page 2

~~~~text
©2024Benewake(Beijing)Co.,Ltd · Allrightsreserved · Subjecttochangewithoutnotice
Maxtransmission
Master/Slave
mode Slave
Stopbit 1 Defaultaddress 0x10
Parity None Addressrange 0x01~0x7F
~~~~

### Supplement page 3

~~~~text
©2024Benewake(Beijing)Co.,Ltd · Allrightsreserved · Subjecttochangewithoutnotice
9600-92160
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
TFmini-SLiDAR
performance and accuracy of different reflectivity are improved, it
MainFeatures Mainapplication scenarios
OperatingRange
Distanceresolution 1cm
Framerate 1-1000Hz(default100Hz)
Ambientlightresistance 70Klux
ProtectionLevel /
Operationtemperature 0℃~60℃
Optical Photobiologicalsafety Class1（EN60825）
~~~~

### Count supplement page 2

~~~~text
parameters Centralwavelength 850nm
Lightsource VCSEL
Supplyvoltage 5V±0.1V
Averagecurrent ≤140mA
Powerconsumption ≤0.7W
Peakcurrent 200mA
Communicationlevel LVTTL（3.3V）
Communicationinterface UART,I²C,I/O
Storagetemperature -20℃~75℃
Cablelength 10cm
Defaultbaud
rate 400kbps
Databit 8
~~~~

### Count supplement page 3

~~~~text
Description Default setting Description Defaultsetting
Communicati
oninterface
andI/O UART UART,I2C andI/O I2C
Framerate Adjustable, 1-1000Hz 100Hz Adjustable, 1-100Hz /
Baudrate
115200bp
Resetof
Resetallthe
settingsto
Resetallthe
settingsto
PS:Refertousermanualformoreinformation
changesinconditionsmaycauseerrorstoincrease
2.Thisisatheoreticalreferencevalue,thereisacertaindeviationintheactualanglevalue.
~~~~
