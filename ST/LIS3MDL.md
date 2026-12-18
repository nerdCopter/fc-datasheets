![Image](LIS3MDL_artifacts/image_000000_db54554f4c4b69814147b63cf4d57edd5e05122ebb7e18a804086865803e06f4.png)

![Image](LIS3MDL_artifacts/image_000001_758c21e4723ccd236f92841da5eabc48d9cddc139ca52d7ac08a40a951678a79.png)

## LIS3MDL

## Datasheet

![Image](LIS3MDL_artifacts/image_000002_4b7ec80859e27e59706cdd49efce4e1930ba1c81bf2bd9e49bd5e1090f978095.png)

## Product status link

[LIS3MDL](https://www.st.com/en/product/lis3mdl?ecmp=tt9470_gl_link_feb2019&rt=ds&id=DS9463)

| Product summary        | Product summary   |
|------------------------|-------------------|
| Order code             | LIS3MDLTR         |
| Temperature range [°C] | -40 to +85        |
| Package                | LGA-12L           |
| Packing                | Tape and reel     |

## Product resources

AN4602 (device application note)

TN0018 (design and soldering)

## Digital output magnetic sensor: ultralow-power, high-performance 3-axis magnetometer

## Features

- Wide supply voltage, 1.9 V to 3.6 V
- Independent IO supply (1.8 V)
- ±4/±8/±12/±16 gauss selectable magnetic full scales
- Continuous and single-conversion modes
- 16-bit data output
- Interrupt generator
- Self-test
- I²C/SPI digital output interface
- Power-down mode / low-power mode
- ECOPACK and RoHS compliant

## Applications

- Magnetometers
- Compasses

## Description

The LIS3MDL is an ultralow-power high-performance 3-axis magnetic sensor with user-selectable full scales of ±4/±8/±12/±16 gauss.

The self-test capability allows the user to check the functioning of the sensor in the final application.

The device may be configured to generate interrupt signals for magnetic field detection.

The LIS3MDL includes an I²C serial bus interface that supports standard and fast mode (100 kHz and 400 kHz) and SPI serial standard interfaces.

The device is available in a small thin plastic, land grid array (LGA) package and is guaranteed to operate over an extended temperature range of -40°C to +85°C.

![Image](LIS3MDL_artifacts/image_000003_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 1 Block diagram and pin description

## 1.1 Block diagram

Figure 1. Block diagram

![Image](LIS3MDL_artifacts/image_000004_2cbcb0b5faa52975883740800b7fbdf544ad73ec51c20c7d6430a1348a6608b0.png)

![Image](LIS3MDL_artifacts/image_000005_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 1.2 Pin description

![Image](LIS3MDL_artifacts/image_000006_f1cc7e634b2f3640105648728145496334ab79ff76e08a6b6586462acf8fe975.png)

TOP VIEW

DIRECTION OF DETECTABLE MAGNETIC FIELDS

Figure 2. Pin description

![Image](LIS3MDL_artifacts/image_000007_97c791b4252067d3fa20401f33c61839798404e2a418525b646c59f6e45dfd5b.png)

Table 1. Pin description

|   Pin# | Name        | Function                                                                                                                   |
|--------|-------------|----------------------------------------------------------------------------------------------------------------------------|
|      1 | SCL SPC     | I²C serial clock (SCL) SPI serial port clock (SPC)                                                                         |
|      2 | Reserved    | Connect to GND                                                                                                             |
|      3 | GND         | Connect to GND                                                                                                             |
|      4 | C1          | Capacitor connection (C1 = 100 nF)                                                                                         |
|      5 | Vdd         | Power supply                                                                                                               |
|      6 | Vdd_IO      | Power supply for I/O pins                                                                                                  |
|      7 | INT         | Interrupt                                                                                                                  |
|      8 | DRDY        | Data ready                                                                                                                 |
|      9 | SDO SA1     | SPI serial data output (SDO) I²C less significant bit of the device address (SA1)                                          |
|     10 | CS          | Enable SPI I²C/SPI mode selection (1: SPI idle mode / I²C communication enabled; 0: SPI communication mode / I²C disabled) |
|     11 | SDA SDI SDO | I²C serial data (SDA) SPI serial data input (SDI) 3-wire interface serial data output (SDO)                                |
|     12 | Reserved    | Connect to GND                                                                                                             |

![Image](LIS3MDL_artifacts/image_000008_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 2 Magnetic and electrical specifications

## 2.1 Magnetic characteristics

@Vdd = 2.5 V, T = 25°C unless otherwise noted. The product is factory calibrated at 2.5 V. The operational power supply range is from 1.9 V to 3.6 V.

Table 2. Magnetic characteristics

| Symbol   | Parameter                   | Test conditions                                           |   Min. | Typ. (1)   |   Max. | Unit       |
|----------|-----------------------------|-----------------------------------------------------------|--------|------------|--------|------------|
| FS       | Measurement range           |                                                           |        | ±4         |        | gauss      |
| FS       | Measurement range           |                                                           |        | ±8         |        | gauss      |
| FS       | Measurement range           |                                                           |        | ±12        |        | gauss      |
| FS       |                             |                                                           |        | ±16        |        | gauss      |
| GN       | Sensitivity                 | FS = ±4 gauss                                             |        | 6842       |        | LSB/ gauss |
| GN       | Sensitivity                 | FS = ±8 gauss                                             |        | 3421       |        | LSB/ gauss |
| GN       | Sensitivity                 | FS = ±12 gauss                                            |        | 2281       |        | LSB/ gauss |
| GN       | Sensitivity                 | FS = ±16 gauss                                            |        | 1711       |        | LSB/ gauss |
| Zgauss   | Zero-gauss level            | FS = ±4 gauss                                             |        | ±1         |        | gauss      |
| RMS      | RMS noise                   | X-axis; FS = ±12 gauss; Ultrahigh-performance mode        |        | 3.2        |        | mgauss     |
| RMS      | RMS noise                   | Y-axis; FS = ±12 gauss Ultrahigh-performance mode         |        | 3.2        |        | mgauss     |
| RMS      | RMS noise                   | Z-axis; FS = ±12 gauss Ultrahigh-performance mode         |        | 4.1        |        | mgauss     |
| NL       | Nonlinearity                | Best-fit straight line FS = ±12 gauss Happlied = ±6 gauss |        | ±0.12      |        | %FS        |
| ST       | Self test (2)               | X-axis FS = ±12 gauss                                     |      1 |            |      3 | gauss      |
| ST       | Self test (2)               | Y-axis FS = ±12 gauss                                     |      1 |            |      3 | gauss      |
| ST       | Self test (2)               | Z-axis FS = ±12 gauss                                     |    0.1 |            |      1 | gauss      |
| DF       | Magnetic disturbance field  | Zero-gauss offset starts to degrade                       |        |            |     50 | gauss      |
| Top      | Operating temperature range |                                                           |    -40 |            |    +85 | °C         |

1. Typical specifications are not guaranteed.

2. Absolute value

![Image](LIS3MDL_artifacts/image_000009_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 2.2 Temperature sensor characteristics

@Vdd = 2.5 V, T = 25°C unless otherwise noted. The product is factory calibrated at 2.5 V.

Table 3. Temperature sensor characteristics

| Symbol   | Parameter                                        | Test conditions   |   Min. | Typ. (1)   |   Max. | Unit   |
|----------|--------------------------------------------------|-------------------|--------|------------|--------|--------|
| TSDr     | Temperature sensor output change vs. temperature | -                 |        | 8          |        | LSB/°C |
| TODR     | Temperature refresh rate (2)                     |                   |        | ODR        |        | Hz     |
| Top      | Operating temperature range                      |                   |    -40 |            |    +85 | °C     |

1. Typical specifications are not guaranteed.

2. If the TEMP\_EN bit in CTRL\_REG1 (20h) is set to1, temperature data is acquired at each conversion cycle. Refer to Table 21.

## 2.3 Electrical characteristics

@Vdd = 2.5 V, T = 25°C unless otherwise noted. The product is factory calibrated at 2.5 V. The operational power supply range is from 1.9 V to 3.6 V.

Table 4. Electrical characteristics

| Symbol   | Parameter                                        | Test conditions   |   Min. |   Typ. (1) | Max.    | Unit   |
|----------|--------------------------------------------------|-------------------|--------|------------|---------|--------|
| Vdd      | Supply voltage                                   |                   |    1.9 |            | 3.6     | V      |
| Vdd_IO   | Power supply for I/O                             |                   |   1.71 |        1.8 | Vdd+0.1 |        |
| Idd_HR   | Current consumption in ultrahigh-resolution mode | ODR = 20 Hz       |        |        270 |         | µA     |
| Idd_LP   | Current consumption in low-power mode            | ODR = 20 Hz       |        |         40 |         | µA     |
| Idd_PD   | Current consumption in power down                |                   |        |          1 |         | µA     |
| Top      | Operating temperature range                      |                   |    -40 |            | +85     | °C     |

1. Typical specifications are not guaranteed.

![Image](LIS3MDL_artifacts/image_000010_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 2.4 Communication interface characteristics

## 2.4.1 SPI - serial peripheral interface

Subject to general operating conditions for Vdd and Top.

Table 5. SPI slave timing values

| Symbol   | Parameter               |   Value (1) - Min. |   Value (1) - Max. | Unit   |
|----------|-------------------------|--------------------|--------------------|--------|
| tc(SPC)  | SPI clock cycle         |                100 |                    | ns     |
| fc(SPC)  | SPI clock frequency     |                    |                 10 | MHz    |
| tsu(CS)  | CS setup time           |                  5 |                    |        |
| th(CS)   | CS hold time            |                 20 |                    |        |
| tsu(SI)  | SDI input setup time    |                  5 |                    |        |
| th(SI)   | SDI input hold time     |                 15 |                    | ns     |
| tv(SO)   | SDO valid output time   |                    |                 50 |        |
| th(SO)   | SDO output hold time    |                  5 |                    |        |
| tdis(SO) | SDO output disable time |                    |                 50 |        |

1. Values are guaranteed at 10 MHz clock frequency for SPI with both 4 and 3 wires, based on characterization results, not tested in production.

Figure 3. SPI slave timing diagram

![Image](LIS3MDL_artifacts/image_000011_d8c6c9f64927bfa535b2f68eb7b3d74dacc0511f2208a0bf31e48a5f993a19b9.png)

Note: Measurement points are done at 0.3*Vdd\_IO and 0.7*Vdd\_IO for both input and output ports.

![Image](LIS3MDL_artifacts/image_000012_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 2.4.2 I²C - inter IC control interface

Subject to general operating conditions for Vdd and Top.

Table 6. I²C slave timing values

| Symbol          | Parameter                                      |   I²C standard mode (1) - Min. |   I²C standard mode (1) - Max. | I²C fast mode (1) - Min.   |   I²C fast mode (1) - Max. | Unit   |
|-----------------|------------------------------------------------|--------------------------------|--------------------------------|----------------------------|----------------------------|--------|
| f(SCL)          | SCL clock frequency                            |                              0 |                            100 | 0                          |                        400 | kHz    |
| tw(SCLL)        | SCL clock low time                             |                            4.7 |                                | 1.3                        |                            | µs     |
| tw(SCLH)        | SCL clock high time                            |                            4.0 |                                | 0.6                        |                            | µs     |
| tsu(SDA)        | SDA setup time                                 |                            250 |                                | 100                        |                            | ns     |
| th(SDA)         | SDA data hold time                             |                              0 |                           3.45 | 0                          |                        0.9 | µs     |
| tr(SDA) tr(SCL) | SDA and SCL rise time                          |                                |                           1000 | 20 + 0.1Cb (2)             |                        300 | ns     |
| tf(SDA) tf(SCL) | SDA and SCL fall time                          |                                |                            300 | 20 + 0.1Cb (2)             |                        300 | ns     |
| th(ST)          | START condition hold time                      |                              4 |                                | 0.6                        |                            | µs     |
| tsu(SR)         | Repeated START condition setup time            |                            4.7 |                                | 0.6                        |                            | µs     |
| tsu(SP)         | STOP condition setup time                      |                              4 |                                | 0.6                        |                            | µs     |
| tw(SP:SR)       | Bus free time between STOP and START condition |                            4.7 |                                | 1.3                        |                            | µs     |

1. Data based on standard I²C protocol requirement, not tested in production.

2. Cb = total capacitance of one bus line, in pF.

Figure 4. I²C slave timing diagram

![Image](LIS3MDL_artifacts/image_000013_458092f359cc3af492bf494980b893a797a9fe0a067432451d86ffbf9cbb1cbf.png)

Note: Measurement points are done at 0.3*Vdd\_IO and 0.7*Vdd\_IO for both ports.

![Image](LIS3MDL_artifacts/image_000014_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 2.5 Absolute maximum ratings

Stresses above those listed as absolute maximum ratings may cause permanent damage to the device. This is a stress rating only and functional operation of the device under these conditions is not implied. Exposure to maximum rating conditions for extended periods may affect device reliability.

Table 7. Absolute maximum ratings

| Symbol   | Ratings                                                              | Maximum value       | Unit   |
|----------|----------------------------------------------------------------------|---------------------|--------|
| Vdd      | Supply voltage                                                       | -0.3 to +4.8        | V      |
| Vdd_IO   | I/O pins supply voltage                                              | -0.3 to +4.8        | V      |
| Vin      | Input voltage on any control pin (SCL/SPC, SDA/SDI/SDO, SDO/SA1, CS) | -0.3 to Vdd_IO +0.3 | V      |
| AUNP     | Acceleration (any axis)                                              | 3,000 for 0.5 ms    | g      |
| AUNP     | Acceleration (any axis)                                              | 10,000 for 0.1 ms   | g      |
| MEF      | Maximum exposed field                                                | 1000                | gauss  |
| TOP      | Operating temperature range                                          | -40 to +85          | °C     |
| TSTG     | Storage temperature range                                            | -40 to +125         | °C     |

Note:

Supply voltage on any pin should never exceed 4.8 V.

![Image](LIS3MDL_artifacts/image_000015_e46bdc0e7809ba9579ebf7be076270e3e3decd5ded2d22965692fce0def1d534.png)

![Image](LIS3MDL_artifacts/image_000016_d50b26ce906e47df6661929281b779eb967e6b061b73f3dfb9ac65439821774a.png)

This device is sensitive to mechanical shock, improper handling can cause permanent damage to the part.

This device is sensitive to electrostatic discharge (ESD), improper handling can cause permanent damage to the part.

![Image](LIS3MDL_artifacts/image_000017_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 3 Terminology and functionality

## 3.1 Sensitivity

Sensitivity describes the gain of the sensor and can be determined, for example, by applying a magnetic field of 1 gauss to it.

## 3.2 Zero-gauss level

Zero-gauss level offset describes the deviation of an actual output signal from the ideal output if no magnetic field is present.

## 3.3 Factory calibration

The IC interface is factory calibrated for sensitivity (So) and zero-gauss level (TyOff).

The trimming values are stored in the device in nonvolatile memory. Each time the device is turned on, the trimming parameters are downloaded to the registers to be employed during active operation, which allows using the device without further calibration.

![Image](LIS3MDL_artifacts/image_000018_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

![Image](LIS3MDL_artifacts/image_000019_e75483db6b1d257dde627d78720def4d9eade7f7cdcbcd568f43c741fdf23898.png)

## 4 Application hints

Figure 5. LIS3MDL electrical connections

![Image](LIS3MDL_artifacts/image_000020_0a6f0450f406f2620762ea5f19854869dd1d9233b3918f8a32f3591fa0b47def.png)

## 4.1 External capacitors

The LIS3MDL requires one external capacitor (C1 = 100 nF) connected between pin 4 and GND.

The device core power supply line (Vdd) needs one high-frequency decoupling capacitor (C3 = 100 nF, ceramic) as near as possible to the supply pin, and a low-frequency electrolytic capacitor (C2 = 1 µF). All the voltage and ground supplies must be present at the same time to have proper behavior of the IC (refer to Figure 5).

The functionality of the device and the measured magnetic field data are selectable and accessible through the I²C / SPI interfaces.

The functions, the threshold, and the timing of the interrupt pin (INT) can be completely programmed by the user through the I²C / SPI interfaces.

When the I²C or 3-wire SPI is used, the SDO/SA1 pin must be connected to Vdd\_IO or GND.

## 4.2 Soldering information

The LGA package is compliant with the ECOPACK and RoHS standard.

It is qualified for soldering heat resistance according to JEDEC J-STD-020.

For land pattern and soldering recommendations, consult technical note TN0018 available on www.st.com.

## 4.3 High-current wiring effects

High current in wiring and printed circuit traces can cause errors in magnetic field measurements for compassing.

Conductor-generated magnetic fields add to the Earth's magnetic field, causing errors in compass heading computation.

Keep currents higher than 10 mA a few millimeters away from the sensor IC.

![Image](LIS3MDL_artifacts/image_000021_d551e6a39f2d00905869cd0848007f06952cfb7706c0b3644bc3e9782cc49773.png)

![Image](LIS3MDL_artifacts/image_000022_df1719a7b4df861a5dbb4c0f362596fe05ffedd0990e46c60fe5b4c7d92a6299.png)

## 5 Digital interfaces

The registers embedded in the LIS3MDL may be accessed through both the I²C and SPI serial interfaces. The latter may be software configured to operate either in 3-wire or 4-wire interface mode.

The serial interfaces are mapped to the same pads. To select/exploit the I²C interface, the CS line must be tied high (that is, connected to Vdd\_IO).

Table 8. Serial interface pin description

| Pin name   | Pin description                                                                                                            |
|------------|----------------------------------------------------------------------------------------------------------------------------|
| CS         | Enable SPI I²C/SPI mode selection (1: SPI idle mode / I²C communication enabled; 0: SPI communication mode / I²C disabled) |
| SCL SPC    | I²C serial clock (SCL) SPI serial port clock (SPC)                                                                         |
| SDA        | I²C serial data (SDA)                                                                                                      |
| SDI        | SPI serial data input (SDI)                                                                                                |
| SDO        | 3-wire interface serial data output (SDO)                                                                                  |
| SA1        | I²C less significant bit of the device address (SA1)                                                                       |
| SDO        | SPI serial data output (SDO)                                                                                               |

## 5.1 I²C serial interface

The LIS3MDL I²C is a bus slave. The I²C is employed to write data to registers whose content can also be read back.

The relevant I²C terminology is given in the table below.

Table 9. I²C terminology

| Term        | Description                                                                              |
|-------------|------------------------------------------------------------------------------------------|
| Transmitter | The device that sends data to the bus                                                    |
| Receiver    | The device that receives data from the bus                                               |
| Master      | The device that initiates a transfer, generates clock signals, and terminates a transfer |
| Slave       | The device addressed by the master                                                       |

There are two signals associated with the I²C bus: the serial clock line (SCL) and the serial data line (SDA). The latter is a bidirectional line used for sending and receiving the data to/from the interface. Both lines must be connected to Vdd\_IO through an external pull-up resistor. When the bus is free, both the lines are high.

The I²C interface is compliant with fast mode (400 kHz) I²C standards, as well as with normal mode.

When the I²C interface is used, the SDO/SA1 pin has to be connected to Vdd\_IO or GND.

![Image](LIS3MDL_artifacts/image_000023_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 5.1.1 I²C operation

The transaction on the bus is started through a START (ST) signal. A START condition is defined as a high to low transition on the data line while the SCL line is held high. After this has been transmitted by the master, the bus is considered busy. The next byte of data transmitted after the start condition contains the address of the slave in the first seven bits and the eighth bit tells whether the master is receiving data from the slave or transmitting data to the slave. When an address is sent, each device in the system compares the first seven bits after a start condition with its address. If they match, the device considers itself addressed by the master.

The slave address (SAD) associated to the LIS3MDL is 00111x0b, whereas the x bit is modified by the SDO/SA1 pin in order to modify the device address. If the SDO/SA1 pin is connected to the voltage supply, the address is 0011110b, otherwise, if the SDO/SA1 pin is connected to ground, the address is 0011100b.

Data transfer with acknowledge is mandatory. The transmitter must release the SDA line during the acknowledge pulse. The receiver must then pull the data line low so that it remains stable low during the HIGH period of the acknowledge clock pulse. A receiver that has been addressed is obliged to generate an acknowledge after each byte of data received.

The I²C embedded inside the LIS3MDL behaves like a slave device and the following protocol must be adhered to. After the START condition (ST) a slave address is sent, once a slave acknowledge (SAK) has been returned, an 8-bit subaddress (SUB) is transmitted: the 7 LSb represent the actual register address while the MSb enables address autoincrement. If the MSb of the SUB field is 1, the SUB (register address) is automatically increased to allow multiple data read/write.

The slave address is completed with a read/write bit. If the bit is 1 (read), a repeated START (SR) condition must be issued after the two subaddress bytes; if the bit is 0 (write) the master transmits to the slave with direction unchanged. Table 10 explains how the SAD+read/write bit pattern is composed, listing all the possible configurations.

Table 10. SAD+read/write patterns

| Command   |   SAD[6:2] |   SAD[1] = SDO/SA1 |   SAD[0] |   R/W | SAD+R/W        |
|-----------|------------|--------------------|----------|-------|----------------|
| Read      |      00111 |                  0 |        0 |     1 | 00111001 (39h) |
| Write     |      00111 |                  0 |        0 |     0 | 00111000 (38h) |
| Read      |      00111 |                  1 |        0 |     1 | 00111101 (3Dh) |
| Write     |      00111 |                  1 |        0 |     0 | 00111100 (3Ch) |

## Table 11. Transfer when master is writing one byte to slave

| Master   | ST   | SAD + W   |     | SUB   |     | DATA   |     | SP   |
|----------|------|-----------|-----|-------|-----|--------|-----|------|
| Slave    |      |           | SAK |       | SAK |        | SAK |      |

## Table 12. Transfer when master is writing multiple bytes to slave

| Master   | ST   | SAD + W   |     | SUB   |     | DATA   |     | DATA   |     | SP   |
|----------|------|-----------|-----|-------|-----|--------|-----|--------|-----|------|
| Slave    |      |           | SAK |       | SAK |        | SAK |        | SAK |      |

## Table 13. Transfer when master is receiving (reading) one byte of data from slave

| Master   | ST   | SAD + W   |     | SUB   |     | SR   | SAD + R   |     |      | NMAK   | SP   |
|----------|------|-----------|-----|-------|-----|------|-----------|-----|------|--------|------|
| Slave    |      |           | SAK |       | SAK |      |           | SAK | DATA |        |      |

## Table 14. Transfer when master is receiving (reading) multiple bytes of data from slave

| Master   | ST   | SAD+ W   |     | SUB   | SR   | SAD+ R   |      | MAK   | MAK   | NMAK SP   |
|----------|------|----------|-----|-------|------|----------|------|-------|-------|-----------|
| Slave    |      |          | SAK |       | SAK  | SAK      | DATA | DATA  | DATA  |           |

![Image](LIS3MDL_artifacts/image_000024_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

![Image](LIS3MDL_artifacts/image_000025_088ad09745a8363aba3f5b04606920499cfab56faf577394967e9d3089baf1e9.png)

Data are transmitted in byte format (DATA). Each data transfer contains 8 bits. The number of bytes transferred per transfer is unlimited. Data is transferred with the most significant bit (MSb) first. If a receiver cannot receive another complete byte of data until it has performed some other function, it can hold the clock line SCL low to force the transmitter into a wait state. Data transfer only continues when the receiver is ready for another byte and releases the data line. If a slave receiver does not acknowledge the slave address (that is, it is not able to receive because it is performing some real-time function) the data line must be left high by the slave. The master can then abort the transfer. A low to high transition on the SDA line while the SCL line is high is defined as a STOP condition. Each data transfer must be terminated by the generation of a STOP (SP) condition.

In order to read multiple bytes, it is necessary to assert the most significant bit of the subaddress field. In other words, SUB(7) must be equal to 1, while SUB(6-0) represents the address of the first register to be read. In the presented communication format, MAK is master acknowledge and NMAK is no master acknowledge.

![Image](LIS3MDL_artifacts/image_000026_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

![Image](LIS3MDL_artifacts/image_000027_088ad09745a8363aba3f5b04606920499cfab56faf577394967e9d3089baf1e9.png)

## 5.2 SPI bus interface

The LIS3MDL SPI is a bus slave. The SPI allows writing to and reading from the registers of the device.

The serial interface interacts with the application using four wires: CS, SPC, SDI, and SDO.

Figure 6. Read and write protocol

![Image](LIS3MDL_artifacts/image_000028_798de8d6f8a4fa8cc57c88c9a3240a45a553a3819a0cd8a4022000d5be521a3b.png)

CS enables the serial port and it is controlled by the SPI master. It goes low at the start of the transmission and goes back high at the end. SPC is the serial port clock and it is controlled by the SPI master. It is stopped high when CS is high (no transmission). SDI and SDO are respectively the serial port data input and output. Those lines are driven at the falling edge of SPC and should be captured at the rising edge of SPC.

Both the read register and write register commands are completed in 16 clock pulses or in multiples of 8 in the case of multiple byte read/write. Bit duration is the time between two falling edges of SPC. The first bit (bit 0) starts at the first falling edge of SPC after the falling edge of CS while the last bit (bit 15, bit 23, ...) starts at the last falling edge of SPC just before the rising edge of CS.

bit 0: RW bit. When 0, the data DI(7:0) is written into the device. When 1, the data DO(7:0) from the device is read. In the latter case, the chip drives SDO at the start of bit 8.

bit 1: MS bit. When 0, the address remains unchanged in multiple read/write commands. When 1, the address is autoincremented in multiple read/write commands.

bit 2-7: address AD(5:0). This is the address field of the indexed register.

bit 8-15: data DI(7:0) (write mode). This is the data that is written into the device (MSb first).

bit 8-15: data DO(7:0) (read mode). This is the data that is read from the device (MSb first).

In multiple read/write commands further blocks of 8 clock periods are added. When the MS bit is 0, the address used to read/write data remains the same for every block. When the MS bit is 1, the address used to read/write data is increased at every block.

The function and the behavior of SDI and SDO remain unchanged.

![Image](LIS3MDL_artifacts/image_000029_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

![Image](LIS3MDL_artifacts/image_000030_088ad09745a8363aba3f5b04606920499cfab56faf577394967e9d3089baf1e9.png)

## 5.2.1 SPI read

Figure 7. SPI read

![Image](LIS3MDL_artifacts/image_000031_ce3d2f77e4151c97fbe9671e6f2476173ea328374f595065cdefea476dcef93d.png)

The SPI read command is performed with 16 clock pulses. A multiple byte read command is performed by adding blocks of 8 clock pulses to the previous one.

bit 0: READ bit. The value is 1.

bit 1: MS bit. When 0, does not increment the address; when 1, increments the address in multiple reads.

bit 2-7: address AD(5:0). This is the address field of the indexed register.

bit 8-15: data DO(7:0) (read mode). This is the data that is read from the device (MSb first).

bit 16-... : data DO(...-8). Further data in multiple byte reads.

Figure 8. Multiple byte SPI read protocol (2-byte example)

![Image](LIS3MDL_artifacts/image_000032_d244f1ce3ddb21b3fc1317e593eb67078bae7b37605355f7a870fb26e11f9f7d.png)

![Image](LIS3MDL_artifacts/image_000033_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

![Image](LIS3MDL_artifacts/image_000034_088ad09745a8363aba3f5b04606920499cfab56faf577394967e9d3089baf1e9.png)

## 5.2.2 SPI write

Figure 9. SPI write protocol

![Image](LIS3MDL_artifacts/image_000035_ac20319e207bdcc286a1e117451db187f9fee7fcb181850c93c3a1c2770835bb.png)

The SPI write command is performed with 16 clock pulses. A multiple byte write command is performed by adding blocks of 8 clock pulses to the previous one.

bit 0: WRITE bit. The value is 0.

bit 1: MS bit. When 0, does not increment the address; when 1, increments the address in multiple writes.

bit 2 -7: address AD(5:0). This is the address field of the indexed register.

bit 8-15: data DI(7:0) (write mode). This is the data that is written inside the device (MSb first).

bit 16-... : data DI(...-8). Further data in multiple byte writes.

Figure 10. Multiple byte SPI write protocol (2-byte example)

![Image](LIS3MDL_artifacts/image_000036_fd565733630d2e5d837ed268d80425630498821605ed471f4fe32a72ab2e7352.png)

![Image](LIS3MDL_artifacts/image_000037_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

![Image](LIS3MDL_artifacts/image_000038_088ad09745a8363aba3f5b04606920499cfab56faf577394967e9d3089baf1e9.png)

## 5.2.3 SPI read in 3-wire mode

3-wire mode is entered by setting bit SIM to 1 (SPI serial interface mode selection) in CTRL\_REG3 (22h). When 3-wire mode is used, the SDO/SA1 pin has to be connected to GND or Vdd\_IO.

Figure 11. SPI read protocol in 3-wire mode

![Image](LIS3MDL_artifacts/image_000039_d8737d6fa8db82e69984cd341fd01e7a12f3bcbfec96f4e63116c100f4c527f8.png)

The SPI read command is performed with 16 clock pulses:

bit 0: READ bit. The value is 1.

bit 1: MS bit. When 0, does not increment the address; when 1, increments the address in multiple reads.

bit 2-7: address AD(5:0). This is the address field of the indexed register.

bit 8-15: data DO(7:0) (read mode). This is the data that is read from the device (MSb first).

A multiple read command is also available in 3-wire mode.

![Image](LIS3MDL_artifacts/image_000040_cfc61aa9e1ab42403b3215cfd9f6bc64023a0f99b826b5504d32401b9cb6a6b5.png)

## 6 Register mapping

The table below provides a list of the 8-bit registers embedded in the device and their respective addresses.

Table 15. Register address map

| Name             | Type   | Register address - Hex   | Register address - Binary   | Default   | Comment             |
|------------------|--------|--------------------------|-----------------------------|-----------|---------------------|
| Reserved         |        | 00 - 04                  | --                          | --        | Reserved            |
| OFFSET_X_REG_L_M | R/W    | 05                       | 00000101                    | 00000000  | Hard-iron registers |
| OFFSET_X_REG_H_M | R/W    | 06                       | 00000110                    | 00000000  | Hard-iron registers |
| OFFSET_Y_REG_L_M | R/W    | 07                       | 00000111                    | 00000000  | Hard-iron registers |
| OFFSET_Y_REG_H_M | R/W    | 08                       | 00001000                    | 00000000  | Hard-iron registers |
| OFFSET_Z_REG_L_M | R/W    | 09                       | 00001001                    | 00000000  | Hard-iron registers |
| OFFSET_Z_REG_H_M | R/W    | 0A                       | 00001010                    | 00000000  | Hard-iron registers |
| Reserved         |        | 0B - 0E                  | --                          | --        | Reserved            |
| WHO_AM_I         | R      | 0F                       | 0000 1111                   | 00111101  | Dummy register      |
| Reserved         |        | 10 - 1F                  | --                          | --        | Reserved            |
| CTRL_REG1        | R/W    | 20                       | 0010 0000                   | 00010000  |                     |
| CTRL_REG2        | R/W    | 21                       | 0010 0001                   | 00000000  |                     |
| CTRL_REG3        | R/W    | 22                       | 0010 0010                   | 00000011  |                     |
| CTRL_REG4        | R/W    | 23                       | 0010 0011                   | 00000000  |                     |
| CTRL_REG5        | R/W    | 24                       | 0010 0100                   | 00000000  |                     |
| Reserved         |        | 25 - 26                  | --                          | --        | Reserved            |
| STATUS_REG       | R      | 27                       | 0010 0111                   | Output    |                     |
| OUT_X_L          | R      | 28                       | 0010 1000                   | Output    |                     |
| OUT_X_H          | R      | 29                       | 0010 1001                   | Output    |                     |
| OUT_Y_L          | R      | 2A                       | 0010 1010                   | Output    |                     |
| OUT_Y_H          | R      | 2B                       | 0010 1011                   | Output    |                     |
| OUT_Z_L          | R      | 2C                       | 0010 1100                   | Output    |                     |
| OUT_Z_H          | R      | 2D                       | 0010 1101                   | Output    |                     |
| TEMP_OUT_L       | R      | 2E                       | 0010 1110                   | Output    |                     |
| TEMP_OUT_H       | R      | 2F                       | 0010 1111                   | Output    |                     |
| INT_CFG          | R/W    | 30                       | 00110000                    | 11101000  |                     |
| INT_SRC          | R      | 31                       | 00110001                    | 00000000  |                     |
| INT_THS_L        | R/W    | 32                       | 00110010                    | 00000000  |                     |
| INT_THS_H        | R/W    | 33                       | 00110011                    | 00000000  |                     |

Reserved registers or those not listed in the table above must not be changed. Writing to those registers may cause permanent damage to the device.

The content of the registers that are loaded at boot should not be changed. They contain the factory calibration values. Their content is automatically restored when the device is powered up.

![Image](LIS3MDL_artifacts/image_000041_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 7 Registers description

## 7.1 OFFSET\_X\_REG\_L\_M (05h) and OFFSET\_X\_REG\_H\_M (06h)

These registers comprise a 16-bit register and represent X hard-iron offset in order to compensate environmental effects (data in two's complement). These values act on the magnetic output data value in order to delete the environmental offset.

## 7.2 OFFSET\_Y\_REG\_L\_M (07h) and OFFSET\_Y\_REG\_H\_M (08h)

These registers comprise a 16-bit register and represent Y hard-iron offset in order to compensate environmental effects (data in two's complement). These values act on the magnetic output data value in order to delete the environmental offset.

## 7.3 OFFSET\_Z\_REG\_L\_M (09h) and OFFSET\_Z\_REG\_H\_M (0Ah)

These registers comprise a 16-bit register and represent Z hard-iron offset in order to compensate environmental effects (data in two's complement). These values act on the magnetic output data value in order to delete the environmental offset.

## 7.4 WHO\_AM\_I (0Fh)

Device identification register

Table 16. WHO\_AM\_I register

| 0   | 0   | 1   | 1   | 1   | 1   | 0   | 1   |
|-----|-----|-----|-----|-----|-----|-----|-----|

![Image](LIS3MDL_artifacts/image_000042_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 7.5 CTRL\_REG1 (20h)

## Table 17. CTRL\_REG1 register

| TEMP_EN   | OM1   | OM0   | DO2   | DO1   | DO0   | FAST_ODR   | ST   |
|-----------|-------|-------|-------|-------|-------|------------|------|

Table 18. CTRL\_REG1 description

| TEMP_EN   | Enables temperature sensor. Default value: 0 (0: temperature sensor disabled; 1: temperature sensor enabled)                    |
|-----------|---------------------------------------------------------------------------------------------------------------------------------|
| OM[1:0]   | X and Y axes operative mode selection (refer to Table 20). Default value: 00                                                    |
| DO[2:0]   | Output data rate selection (refer to Table 21). Default value: 100                                                              |
| FAST_ODR  | FAST_ODR enables data rates higher than 80 Hz (refer to Table 19). Default value: 0 (0: FAST_ODR disabled; 1: FAST_ODR enabled) |
| ST        | Enables self-test. Default value: 0 (0: self-test disabled; 1: self-test enabled)                                               |

Table 19. Data rate configuration

| DO2   | DO1   | DO0   |   FAST_ODR |   ODR [Hz] | OM   |
|-------|-------|-------|------------|------------|------|
| X     | X     | X     |          1 |       1000 | LP   |
| X     | X     | X     |          1 |        560 | MP   |
| X     | X     | X     |          1 |        300 | HP   |
| X     | X     | X     |          1 |        155 | UHP  |

Table 20. X and Y axes operating mode selection

|   OM1 |   OM0 | Operating mode for X and Y axes   |
|-------|-------|-----------------------------------|
|     0 |     0 | Low-power mode                    |
|     0 |     1 | Medium-performance mode           |
|     1 |     0 | High-performance mode             |
|     1 |     1 | Ultrahigh-performance mode        |

Table 21. Output data rate configuration

|   DO2 |   DO1 |   DO0 |   ODR [Hz] |
|-------|-------|-------|------------|
|     0 |     0 |     0 |      0.625 |
|     0 |     0 |     1 |       1.25 |
|     0 |     1 |     0 |        2.5 |
|     0 |     1 |     1 |          5 |
|     1 |     0 |     0 |         10 |
|     1 |     0 |     1 |         20 |
|     1 |     1 |     0 |         40 |
|     1 |     1 |     1 |         80 |

![Image](LIS3MDL_artifacts/image_000043_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 7.6 CTRL\_REG2 (21h)

## Table 22. CTRL\_REG2 register

| 0 (1)   | FS1   | FS0   | 0 (1)   | REBOOT   | SOFT_RST   | 0 (1)   | 0 (1)   |
|---------|-------|-------|---------|----------|------------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 23. CTRL\_REG2 description

| FS[1:0]   | Full-scale configuration (refer to Table 24). Default value: 00                                  |
|-----------|--------------------------------------------------------------------------------------------------|
| REBOOT    | Reboots memory content. Default value: 0 (0: normal mode; 1: reboot memory content)              |
| SOFT_RST  | Configuration registers and user register reset function. (0: default value; 1: reset operation) |

Table 24. Full-scale selection

|   FS1 |   FS0 | Full-scale   |
|-------|-------|--------------|
|     0 |     0 | ±4 gauss     |
|     0 |     1 | ±8 gauss     |
|     1 |     0 | ±12 gauss    |
|     1 |     1 | ±16 gauss    |

## 7.7 CTRL\_REG3 (22h)

## Table 25. CTRL\_REG3 register

| 0 (1)   | 0 (1)   | LP   | 0 (1)   | 0 (1)   | SIM   | MD1   | MD0   |
|---------|---------|------|---------|---------|-------|-------|-------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 26. CTRL\_REG3 description

| LP      | Low-power mode configuration. Default value: 0 If this bit is 1, DO[2:0] is set to 0.625 Hz and the system performs, for each channel, the minimum number of averages. Once the bit is set to 0, the magnetic data rate is configured by the DO bits in the CTRL_REG1 (20h) register.   |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SIM     | SPI serial interface mode selection. Default value: 0 (0: 4-wire interface; 1: 3-wire interface)                                                                                                                                                                                        |
| MD[1:0] | Operating mode selection (refer to Table 27). Default value: 11                                                                                                                                                                                                                         |

Table 27. System operating mode selection

|   MD1 |   MD0 | Mode                                                                                                         |
|-------|-------|--------------------------------------------------------------------------------------------------------------|
|     0 |     0 | Continuous-conversion mode                                                                                   |
|     0 |     1 | Single-conversion mode Single-conversion mode has to be used with sampling frequency from 0.625 Hz to 80 Hz. |
|     1 |     0 | Power-down mode                                                                                              |
|     1 |     1 | Power-down mode                                                                                              |

![Image](LIS3MDL_artifacts/image_000044_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 7.8 CTRL\_REG4 (23h)

## Table 28. CTRL\_REG4 register

| 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | OMZ1   | OMZ0   | BLE   | 0 (1)   |
|---------|---------|---------|---------|--------|--------|-------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 29. CTRL\_REG4 description

| OMZ[1:0]   | Z-axis operative mode selection (refer to Table 30). Default value: 00                                          |
|------------|-----------------------------------------------------------------------------------------------------------------|
| BLE        | Big/little endian data selection. Default value: 0 (0: data LSb at lower address; 1: data MSb at lower address) |

Table 30. Z-axis operating mode selection

|   OMZ1 |   OMZ0 | Operating mode for Z-axis   |
|--------|--------|-----------------------------|
|      0 |      0 | Low-power mode              |
|      0 |      1 | Medium-performance mode     |
|      1 |      0 | High-performance mode       |
|      1 |      1 | Ultrahigh-performance mode  |

## 7.9 CTRL\_REG5 (24h)

## Table 31. CTRL\_REG5 register

| FAST_READ   | BDU   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   | 0 (1)   |
|-------------|-------|---------|---------|---------|---------|---------|---------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 32. CTRL\_REG5 description

| FAST_READ   | FAST READ allows reading the high part of DATA OUT only in order to increase reading efficiency. Default value: 0 (0: FAST_READ disabled; 1: FAST_READ enabled)   |
|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BDU         | Block data update for magnetic data. Default value: 0 (0: continuous update; 1: output registers not updated until MSb and LSb have been read)                    |

![Image](LIS3MDL_artifacts/image_000045_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 7.10 STATUS\_REG (27h)

## Table 33. STATUS\_REG register

| ZYXOR   | ZOR   | YOR   | XOR   | ZYXDA   | ZDA   | YDA   | XDA   |
|---------|-------|-------|-------|---------|-------|-------|-------|

## Table 34. STATUS\_REG description

| ZYXOR   | X-, Y- and Z-axis data overrun. Default value: 0 (0: no overrun has occurred; 1: a new set of data has overwritten the previous set)   |
|---------|----------------------------------------------------------------------------------------------------------------------------------------|
| ZOR     | Z-axis data overrun. Default value: 0 (0: no overrun has occurred; 1: new data for the Z-axis has overwritten the previous data)       |
| YOR     | Y-axis data overrun. Default value: 0 (0: no overrun has occurred; 1: new data for the Y-axis has overwritten the previous data)       |
| XOR     | X-axis data overrun. Default value: 0 (0: no overrun has occurred; 1: new data for the X-axis has overwritten the previous data)       |
| ZYXDA   | X-, Y- and Z-axis new data available. Default value: 0 (0: a new set of data is not yet available; 1: a new set of data is available)  |
| ZDA     | Z-axis new data available. Default value: 0 (0: new data for the Z-axis is not yet available; 1: new data for the Z-axis is available) |
| YDA     | Y-axis new data available. Default value: 0 (0: new data for the Y-axis is not yet available; 1: new data for the Y-axis is available) |
| XDA     | X-axis new data available. Default value: 0 (0: new data for the X-axis is not yet available; 1: new data for the X-axis is available) |

## 7.11 OUT\_X\_L (28h), OUT\_X\_H (29h)

X-axis data output. The value of the magnetic field is expressed as two's complement.

## 7.12 OUT\_Y\_L (2Ah), OUT\_Y\_H (2Bh)

Y-axis data output. The value of the magnetic field is expressed as two's complement.

## 7.13 OUT\_Z\_L (2Ch), OUT\_Z\_H (2Dh)

Z-axis data output. The value of the magnetic field is expressed as two's complement.

## 7.14 TEMP\_OUT\_L (2Eh), TEMP\_OUT\_H (2Fh)

Temperature sensor data. The value of the temperature is expressed as two's complement.

![Image](LIS3MDL_artifacts/image_000046_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 7.15 INT\_CFG (30h)

## Table 35. INT\_CFG register

| XIEN   | YIEN   | ZIEN   | 0 (1)   | 1   | IEA   | LIR   | IEN   |
|--------|--------|--------|---------|-----|-------|-------|-------|

1. This bit must be set to 0 for the correct operation of the device.

## Table 36. INT\_CFG description

| XIEN   | Enables interrupt generation on the X-axis. Default value: 1 (0: disable interrupt request; 1: enable interrupt request)                                                                    |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| YIEN   | Enables interrupt generation on the Y-axis. Default value: 1 (0: disable interrupt request; 1: enable interrupt request)                                                                    |
| ZIEN   | Enables interrupt generation on the Z-axis. Default value: 1 (0: disable interrupt request; 1: enable interrupt request)                                                                    |
| IEA    | Interrupt active configuration on INT. Default value: 0 (0: low; 1: high)                                                                                                                   |
| LIR    | Latch interrupt request. Default value: 0 (0: interrupt request latched; 1: interrupt request not latched) Once latched, the INT pin remains in the same state until INT_SRC (31h) is read. |
| IEN    | Enables the interrupt on the INT pin. Default value: 0 (0: disabled; 1: enabled)                                                                                                            |

## 7.16 INT\_SRC (31h)

## Table 37. INT\_SRC register

| PTH_X   | PTH_Y   | PTH_Z   | NTH_X   | NTH_Y   | NTH_Z   | MROI   | INT   |
|---------|---------|---------|---------|---------|---------|--------|-------|

## Table 38. INT\_SRC description

| PTH_X   | Value on the X-axis exceeds the threshold on the positive side. Default value: 0   |
|---------|------------------------------------------------------------------------------------|
| PTH_Y   | Value on the Y-axis exceeds the threshold on the positive side. Default value: 0   |
| PTH_Z   | Value on the Z-axis exceeds the threshold on the positive side. Default value: 0   |
| NTH_X   | Value on the X-axis exceeds the threshold on the negative side. Default value: 0   |
| NTH_Y   | Value on the Y-axis exceeds the threshold on the negative side. Default value: 0   |
| NTH_Z   | Value on the Z-axis exceeds the threshold on the negative side. Default value: 0   |
| MROI    | Internal measurement range overflow on the magnetic value. Default value: 0        |
| INT     | This bit signals when an interrupt event occurs.                                   |

![Image](LIS3MDL_artifacts/image_000047_13dd880e0bdaf9ced7c01a67ddb33b07ab973f7afc91b037a1423359206109d8.png)

## 7.17 INT\_THS\_L(32h), INT\_THS\_H(33h)

Interrupt threshold. Default value: 0.

The value is expressed in 16-bit unsigned.

Even if the threshold is expressed in absolute value, the device detects both positive and negative thresholds.

Table 39. INT\_THS\_L\_M

![Image](LIS3MDL_artifacts/image_000048_2a443c9b094ac7465561b879d4fbe3ce2df496932cefe9266a83384ab4210281.png)

1. This bit must be set to 0 for the correct operation of the device.

![Image](LIS3MDL_artifacts/image_000049_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## 8 Package information

In order to meet environmental requirements, ST offers these devices in different grades of ECOPACK packages, depending on their level of environmental compliance. ECOPACK specifications, grade definitions and product status are available at: www.st.com. ECOPACK is an ST trademark.

## 8.1 LGA-12L package information

Figure 12. LGA-12 2.0 x 2.0 x 1.0 mm package outline and mechanical data

![Image](LIS3MDL_artifacts/image_000050_0ddc0a5788a6790d223af327fedd7c5cfc1d0369ed6d219018a48849baf9e155.png)

![Image](LIS3MDL_artifacts/image_000051_945a66b243da673c4c3095df121211f5f32b5b0b9fc62f1642d4066ca6603cdf.png)

![Image](LIS3MDL_artifacts/image_000052_195051e14ea0789a9219c9c7c42d2677dceaf1707607bcbc7810437f3bfe0279.png)

Dimensions are in millimeter unless otherwise specified General Tolerance is +/-0.1mm unless otherwise specified

## OUTER DIMENSIONS

| ITEM              | DIMENSION [mm]   | TOLERANCE [mm]   |
|-------------------|------------------|------------------|
| ] L [ h t g n e L | 0 0 . 2          | 5 1 . 0 ±        |
| ] W [ h t d i W   | 0 0 . 2          | 5 1 . 0 ±        |
| ] H [ t h g i e H | 7 2 0 . 1        | X A M            |

8365767\_5

![Image](LIS3MDL_artifacts/image_000053_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Revision history

Table 41. Document revision history

| Date        |   Version | Changes                                                                                                                                                                                                                                                                                    |
|-------------|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 01-Feb-2013 |         1 | Initial release                                                                                                                                                                                                                                                                            |
| 22-Apr-2013 |         2 | Updated note on page 12 Product status changed from preliminary data to production data                                                                                                                                                                                                    |
| 12-Dec-2014 |         3 | Added FAST_ODR bit to Table 18: CTRL_REG1 register and Table 19: CTRL_REG1 description Added FAST_READ bit to Table 32: CTRL_REG5 register and Table 33: CTRL_REG5 description Updated Table 16: Register address map Minor textual updates throughout document                            |
| 15-May-2015 |         4 | Added Table 20: Data rate configuration                                                                                                                                                                                                                                                    |
| 28-Oct-2015 |         5 | Updated registers 32h and 33h in Table 16: Register address map                                                                                                                                                                                                                            |
| 02-May-2017 |         6 | Updated Table 1: Device summary Updated default values of INT_CFG (30h)                                                                                                                                                                                                                    |
| 05-Dec-2023 |         7 | Updated Notes below Figure 3. SPI slave timing diagram and Figure 4. I²C slave timing diagram Added hard-iron offset registers OFFSET_X_REG_L_M (05h) and OFFSET_X_REG_H_M (06h) through OFFSET_Z_REG_L_M (09h) and OFFSET_Z_REG_H_M (0Ah) Updated Section 8.1 LGA-12L package information |

![Image](LIS3MDL_artifacts/image_000054_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## Contents

|   1 | Block diagram and pin description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | Block diagram and pin description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . . . . . . . . .2          |
|-----|--------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|-----------------------------------------------|
|     | 1.1                                                                                              | Block diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . 2 |
|     | 1.2                                                                                              | Pin description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . 3 |
|   2 | Magnetic and electrical specifications. . . . . . . . . . . . . . . . . . . . . . . . . .        | Magnetic and electrical specifications. . . . . . . . . . . . . . . . . . . . . . . . . .                 | . . . . . . . . . . . . . . . . . . . .4      |
|     | 2.1                                                                                              | Magnetic characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . . . . . . . . . . . 4 |
|     | 2.2                                                                                              | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . .                      | . . . . . . . . . . . . . . . . . . . . . . 5 |
|     | 2.3                                                                                              | Electrical characteristics. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . 5 |
|     | 2.4                                                                                              | Communication interface characteristics . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . . . . . . . 6 |
|     |                                                                                                  | 2.4.1 SPI - serial peripheral interface . . . . . . . . . . . . . . . . . . . . . . . .                   | . . . . . . . . . . . . . . . . . . . . . . 6 |
|     |                                                                                                  | 2.4.2 I²C - inter IC control interface . . . . . . . . . . . . . . . . . . . . . . . . .                  | . . . . . . . . . . . . . . . . . . . . . . 7 |
|     | 2.5                                                                                              | Absolute maximum ratings. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                 | . . . . . . . . . . . . . . . . . . . . . . 8 |
|   3 | Terminology and functionality . . . . . . . . . . . . . . . . .                                  | . . . . . . . . . . . . . .                                                                               | . . . . . . . . . . . . . . . . . . . . . .9  |
|     | 3.1                                                                                              | Sensitivity . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . 9 |
|     | 3.2                                                                                              | Zero-gauss level . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . 9 |
|     | 3.3                                                                                              | Factory calibration. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . 9 |
|   4 | Application hints . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .              | . . . . . . . . . . .                                                                                     | . . . . . . . . . . . . . . . . . . . . .10   |
|     | 4.1                                                                                              | External capacitors . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . . . . . . 10  |
|     | 4.2                                                                                              | Soldering information . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . 10  |
|     | 4.3                                                                                              | High-current wiring effects . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . . . . . . . . . . 10  |
|   5 | Digital interfaces . . . . . . . . . . . . . . . . . . . .                                       | . . . . . . . . . . . . . . . . . . . . . . . .                                                           | . . . . . . . . . . . . . . . . . . . . .11   |
|     | 5.1                                                                                              | I²C serial interface. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . 11  |
|     |                                                                                                  | 5.1.1 I²C operation . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . 12  |
|     | 5.2                                                                                              | SPI bus interface. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . .14   |
|     |                                                                                                  | 5.2.1 SPI read . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . 15  |
|     |                                                                                                  | 5.2.2 SPI write . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . . . . . . 16  |
|     |                                                                                                  | 5.2.3 SPI read in 3-wire mode . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                   | . . . . . . . . . . . . . . . . . . . . . 17  |
|   6 | Register mapping. . . . . . . . . . .                                                            | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                                         | . . . . . . . . . . . . . . . . . . . . .18   |
|   7 | Registers description . . . . . . . . . . . . . .                                                | . . . . . . . . . . . . . . . . . . . . . . . . . .                                                       | . . . . . . . . . . . . . . . . . . . . .19   |
|     | 7.1                                                                                              | OFFSET_X_REG_L_M (05h) and OFFSET_X_REG_H_M (06h)                                                         | . . . . . . . . . . . . . . . . . . . . . 19  |
|     | 7.2                                                                                              | OFFSET_Y_REG_L_M (07h) and OFFSET_Y_REG_H_M (08h)                                                         | . . . . . . . . . . . . . . . . . . . . . 19  |
|     | 7.3                                                                                              | OFFSET_Z_REG_L_M (09h) and OFFSET_Z_REG_H_M (0Ah)                                                         | . . . . . . . . . . . . . . . . . . . . . 19  |
|     | 7.4                                                                                              | WHO_AM_I (0Fh) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . . . . . . . . . . . .19   |
|     | 7.5                                                                                              | CTRL_REG1 (20h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . . . . . . . . . . 20  |
|     | 7.6                                                                                              | CTRL_REG2 (21h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .             | . . . . . . . . . . . . . . . . . . . . .21   |

![Image](LIS3MDL_artifacts/image_000055_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

| 7.7                                                                                  | CTRL_REG3 (22h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .21   |
|--------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|-----------------------------------------------------------------|
| 7.8                                                                                  | CTRL_REG4 (23h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22  |
| 7.9                                                                                  | CTRL_REG5 (24h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .22   |
| 7.10                                                                                 | STATUS_REG (27h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .23   |
| 7.11                                                                                 | OUT_X_L (28h), OUT_X_H (29h) . . . . . . . . . . . . . . . . . .                   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23  |
| 7.12                                                                                 | OUT_Y_L (2Ah), OUT_Y_H (2Bh) . . . . . . . . . . . . . . . . .                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23  |
| 7.13                                                                                 | OUT_Z_L (2Ch), OUT_Z_H (2Dh) . . . . . . . . . . . . . . . . .                     | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23  |
| 7.14                                                                                 | TEMP_OUT_L (2Eh), TEMP_OUT_H (2Fh) . . . . . . . . .                               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 23  |
| 7.15                                                                                 | INT_CFG (30h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .24   |
| 7.16                                                                                 | INT_SRC (31h) . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .24   |
| 7.17                                                                                 | INT_THS_L(32h), INT_THS_H(33h). . . . . . . . . . . . . . . .                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 25  |
| 8                                                                                    | Package information. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .26   |
| 8.1                                                                                  | LGA-12L package information. . . . . . . . . . . . . . . . . . . . .               | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26  |
| Revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . .                                                                      | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .27   |
| List of tables . . . . . . . . . . . . . . . . . . . . . . .                         | . . . . . . . . . . . . . . . . . . . . .                                          | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .30   |
| List of figures. . . . . . . . . .                                                   | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .                | . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .31   |

![Image](LIS3MDL_artifacts/image_000056_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## List of tables

| Table 1.   | Pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . . . . . . . . . . . . 3   |
|------------|-------------------------------------------------------------------------------------------------------|-----------------------------------------------------------|
| Table 2.   | Magnetic characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . . 4   |
| Table 3.   | Temperature sensor characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . . . . . . . . . . . . . . . . . . 5   |
| Table 4.   | Electrical characteristics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . 5   |
| Table 5.   | SPI slave timing values. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . . 6   |
| Table 6.   | I²C slave timing values . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . . . . . . . . . . . . 7   |
| Table 7.   | Absolute maximum ratings . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . . 8   |
| Table 8.   | Serial interface pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . 11    |
| Table 9.   | I²C terminology . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . . . . . . . . . . . 11    |
| Table 10.  | SAD+read/write patterns. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 12    |
| Table 11.  | Transfer when master is writing one byte to slave. . . . . . . . . . . . . . . . . . .                | . . . . . . . . . . . . . . . . . . . . . . . . . . 12    |
| Table 12.  | Transfer when master is writing multiple bytes to slave . . . . . . . . . . . . . . .                 | . . . . . . . . . . . . . . . . . . . . . . . . . . 12    |
| Table 13.  | Transfer when master is receiving (reading) one byte of data from slave . . .                         | . . . . . . . . . . . . . . . . . . . . . . . . . . 12    |
| Table 14.  | Transfer when master is receiving (reading) multiple bytes of data from slave                         | . . . . . . . . . . . . . . . . . . . . . . . . . 12      |
| Table 15.  | Register address map . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 18    |
| Table 16.  | WHO_AM_I register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . 19    |
| Table 17.  | CTRL_REG1 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 20    |
| Table 18.  | CTRL_REG1 description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . 20    |
| Table 19.  | Data rate configuration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .     | . . . . . . . . . . . . . . . . . . . . . . . . . . 20    |
| Table 20.  | X and Y axes operating mode selection . . . . . . . . . . . . . . . . . . . . . . . . .               | . . . . . . . . . . . . . . . . . . . . . . . . . . 20    |
| Table 21.  | Output data rate configuration . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 20    |
| Table 22.  | CTRL_REG2 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 21    |
| Table 23.  | CTRL_REG2 description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . 21    |
| Table 24.  | Full-scale selection. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . . . . . . . . . . . 21    |
| Table 25.  | CTRL_REG3 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 21    |
| Table 26.  | CTRL_REG3 description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . 21    |
| Table 27.  | System operating mode selection. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .            | . . . . . . . . . . . . . . . . . . . . . . . . . . 21    |
| Table 28.  | CTRL_REG4 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 22    |
| Table 29.  | CTRL_REG4 description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . 22    |
| Table 30.  | Z-axis operating mode selection . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . 22    |
| Table 31.  | CTRL_REG5 register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .        | . . . . . . . . . . . . . . . . . . . . . . . . . . 22    |
| Table 32.  | CTRL_REG5 description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .          | . . . . . . . . . . . . . . . . . . . . . . . . . . 22    |
| Table 33.  | STATUS_REG register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .         | . . . . . . . . . . . . . . . . . . . . . . . . . . 23    |
| Table 34.  | STATUS_REG description. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . 23    |
| Table 35.  | INT_CFG register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . 24    |
| Table 36.  | INT_CFG description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . 24    |
| Table 37.  | INT_SRC register . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . 24    |
| Table 38.  | INT_SRC description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . 24    |
| Table 39.  | INT_THS_L_M . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . 25    |
| Table 40.  | INT_THS_H_M . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . 25    |
| Table 41.  | Document revision history . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . 27    |

![Image](LIS3MDL_artifacts/image_000057_49ff60ac97c3028ad756263780fe43f05b9010defc3989ebb13bece6f6663b93.png)

## List of figures

| Figure 1.   | Block diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .    | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 2   |
|-------------|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------|
| Figure 2.   | Pin description . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .  | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3   |
| Figure 3.   | SPI slave timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6   |
| Figure 4.   | I²C slave timing diagram . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .       | . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7   |
| Figure 5.   | LIS3MDL electrical connections . . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . . 10    |
| Figure 6.   | Read and write protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .      | . . . . . . . . . . . . . . . . . . . . . . . . . . . 14    |
| Figure 7.   | SPI read . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . | . . . . . . . . . . . . . . . . . . . . . . . . . . . 15    |
| Figure 8.   | Multiple byte SPI read protocol (2-byte example). . . . . . . . . . . . . . . . .                | . . . . . . . . . . . . . . . . . . . . . . . . . . . 15    |
| Figure 9.   | SPI write protocol . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .   | . . . . . . . . . . . . . . . . . . . . . . . . . . . 16    |
| Figure 10.  | Multiple byte SPI write protocol (2-byte example) . . . . . . . . . . . . . . . .                | . . . . . . . . . . . . . . . . . . . . . . . . . . . 16    |
| Figure 11.  | SPI read protocol in 3-wire mode . . . . . . . . . . . . . . . . . . . . . . . . . . .           | . . . . . . . . . . . . . . . . . . . . . . . . . . . 17    |
| Figure 12.  | LGA-12 2.0 x 2.0 x 1.0 mm package outline and mechanical data . . . . .                          | . . . . . . . . . . . . . . . . . . . . . . . . . . . 26    |

![Image](LIS3MDL_artifacts/image_000058_457bee139d7a4fc42b09ed81fadde7ee24881951d413ad9a2d8d1cfac9f1a52b.png)

## IMPORTANT NOTICE - READ CAREFULLY

STMicroelectronics NV and its subsidiaries ("ST") reserve the right to make changes, corrections, enhancements, modifications, and improvements to ST products and/or to this document at any time without notice. Purchasers should obtain the latest relevant information on ST products before placing orders. ST products are sold pursuant to ST's terms and conditions of sale in place at the time of order acknowledgment.

Purchasers are solely responsible for the choice, selection, and use of ST products and ST assumes no liability for application assistance or the design of purchasers' products.

No license, express or implied, to any intellectual property right is granted by ST herein.

Resale of ST products with provisions different from the information set forth herein shall void any warranty granted by ST for such product.

ST and the ST logo are trademarks of ST. For additional information about ST trademarks, refer to www.st.com/trademarks. All other product or service names are the property of their respective owners.

Information in this document supersedes and replaces information previously supplied in any prior versions of this document.

© 2023 STMicroelectronics - All rights reserved
---

## Source notes
- Source: `ST/LIS3MDL.pdf`
- Main text: Docling standard pipeline (layout, tables); figures in `LIS3MDL_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
DS9463 - Rev 7 - December 2023
For further information contact your local STMicroelectronics sales office.
~~~~

### Supplement page 2

~~~~text
AMPLIFIER
CONTROL LOGICCLOCKTRIMMING CIRCUITS
CONVERTERMUX LOGIC
~~~~

### Supplement page 3

~~~~text
GNDDRDY
BOTTOM VIEW
56INT
SD0/SA1
~~~~

### Supplement page 10

~~~~text
55 77
1112
DRDY8
~~~~

### Supplement page 14

~~~~text
AD5 AD4 AD3 AD2 AD1 AD0
DI7 DI6 DI5 DI4 DI3 DI2 DI1 DI0
DO7 DO6 DO5 DO4 DO3 DO2 DO1 DO0
~~~~

### Supplement page 15

~~~~text
DO7 DO6 DO5 DO4 DO3 DO2 DO1 DO0
AD5 AD4 AD3 AD2 AD1 AD0MS
~~~~

### Supplement page 25

~~~~text
THS7 THS6 THS5 THS4 THS3 THS2 THS1 THS0
0(1) THS14 THS13 THS12 THS11 THS10 THS9 THS8
~~~~

### Supplement page 26

~~~~text
 51.0± 00.2 ]L[ htgneL
 51.0± 00.2 ]W[ htdiW
 XAM 720.1 ]H[ thgieH
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
• Wide supply voltage, 1.9 V to 3.6 V
• Independent IO supply (1.8 V)
• ±4/±8/±12/±16 gauss selectable magnetic full scales
• Continuous and single-conversion modes
• Interrupt generator
• I²C/SPI digital output interface
• ECOPACK and RoHS compliant
Description
The LIS3MDL is an ultralow-power high-performance 3-axis magnetic sensor with
user-selectable full scales of ±4/±8/±12/±16 gauss.
The self-test capability allows the user to check the functioning of the sensor in the
final application.
The device may be configured to generate interrupt signals for magnetic field
The LIS3MDL includes an I²C serial bus interface that supports standard and fast
mode (100 kHz and 400 kHz) and SPI serial standard interfaces.
The device is available in a small thin plastic, land grid array (LGA) package and is
guaranteed to operate over an extended temperature range of -40°C to +85°C.
Digital output magnetic sensor:  ultralow-power, high-performance 3-axis magnetometer
For further information contact your local STMicroelectronics sales office.
~~~~

### Count supplement page 2

~~~~text
1 Block diagram and pin description
I (M)
Y+
Z+
Y-
Z-
X+
X-
CHARGE
SCL/SPC
SDA/SDI/SDO
SDO/SA1
CONTROL LOGICCLOCKTRIMMING CIRCUITS
~~~~

### Count supplement page 3

~~~~text
Vdd_IO
C1
SCL/SPC
Res
Vdd Res
BOTTOM VIEW
11 12
SDA/SDI/SDO
10
SD0/SA1
TOP VIEW
DIRECTION OF
DETECTABLE
MAGNETIC FIELDS
X
Z
Y
Table 1. Pin description
SCL
SPC
I²C serial clock (SCL)
SPI serial port clock (SPC)
2 Reserved Connect to GND
4 C1 Capacitor connection (C1 = 100 nF)
5 Vdd Power supply
6 Vdd_IO Power supply for I/O pins
7 INT Interrupt
SDO
SPI serial data output (SDO)
10 CS
SDA
SDI
SDO
I²C serial data (SDA)
SPI serial data input (SDI)
3-wire interface serial data output (SDO)
~~~~

### Count supplement page 4

~~~~text
2 Magnetic and electrical specifications
Y-axis; FS = ±12 gauss
Z-axis; FS = ±12 gauss
Top Operating temperature range -40 +85 °C
1. Typical specifications are not guaranteed.
Magnetic and electrical specifications
~~~~

### Count supplement page 5

~~~~text
1. Typical specifications are not guaranteed.
2.3 Electrical characteristics
Table 4. Electrical characteristics
~~~~

### Count supplement page 6

~~~~text
tc(SPC) SPI clock cycle 100 ns
fc(SPC) SPI clock frequency 10 MHz
tsu(CS) CS setup time 5
th(CS) CS hold time 20
tsu(SI) SDI input setup time 5
th(SI) SDI input hold time 15
tv(SO) SDO valid output time 50
th(SO) SDO output hold time 5
tdis(SO) SDO output disable time 50
SPC
tsu(CS)
tv(SO) th(SO)
th(SI)tsu(SI)
MSB IN
MSB OUT LSB OUT
~~~~

### Count supplement page 7

~~~~text
f(SCL) SCL clock frequency 0 100 0 400 kHz
tw(SCLL) SCL clock low time 4.7 1.3
tw(SCLH) SCL clock high time 4.0 0.6
tsu(SDA) SDA setup time 250 100 ns
th(SDA) SDA data hold time 0 3.45 0 0.9 µs
tr(SDA) tr(SCL) SDA and SCL rise time 1000 20 + 0.1Cb(2) 300
tf(SDA) tf(SCL) SDA and SCL fall time 300 20 + 0.1Cb(2) 300
th(ST) START condition hold time 4 0.6
tsu(SR) Repeated START condition setup time 4.7 0.6
tsu(SP) STOP condition setup time 4 0.6
tw(SP:SR) Bus free time between STOP and START condition 4.7 1.3
~~~~

### Count supplement page 8

~~~~text
3,000 for 0.5 ms g
~~~~

### Count supplement page 9

~~~~text
3 Terminology and functionality
~~~~

### Count supplement page 10

~~~~text
4 Application hints
C3 =100 nF
C2 =1 µF
INT
92
~~~~

### Count supplement page 14

~~~~text
RW
bit 0: RW bit. When 0, the data DI(7:0) is written into the device. When 1, the data DO(7:0) from the device is
~~~~

### Count supplement page 18

~~~~text
6 Register mapping
The table below provides a list of the 8-bit registers embedded in the device and their respective addresses.
INT_THS_L R/W 32 00110010 00000000
~~~~

### Count supplement page 28

~~~~text
Contents
Contents
~~~~

### Count supplement page 29

~~~~text
List of tables ..........................................................................30
~~~~
