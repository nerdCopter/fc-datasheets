![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p1_pic1.png)

Logo

## Introduction

This errata sheet applies to ARTERY AT32F435/437 microcontrollers based on an ARM™ 32-bit Cortex®-M4 core.

The full list of part numbers is shown in Table 2. The products are identifiable as shown in table 1:

- by the revision code marked below the lot number on the device package

| Part number   | Revision code printed on device   |
|---------------|-----------------------------------|
| AT32F435/437  | "A"                               |
|               | "B"                               |

1. The Bit [78:76] Mask\_Version in the device capacity and unique ID (UID base address 0x1FFF F7E8) shows the revision code of the device. That is, the bit [6:4] at the address 0x1FFF7F1 can be used to get the revision code, for example

Revision A: 0b000

Revision B: 0b001

2. Refer to Chapter 2 for details on how to identify the revision code on the different packages.

Table 2. Device summary

| Device   | Part number     |
|----------|-----------------|
| AT32F435 | AT32F435 series |
| AT32F437 | AT32F437 series |

ES0003

Errata Sheet

AT32F435/437 device limitations

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p2_pic1.png)

Logo

## Contents

|   1 | AT32F435/437 device limitations                                                                       |   5 |
|-----|-------------------------------------------------------------------------------------------------------|-----|
| 1.1 | CAN                                                                                                   |   7 |
|     | 1.1.1 Bit stuffing error causes the next data out-of-order during CAN communication                   |   7 |
|     | 1.1.2 Unable to filter RTR bit of standard frame in 32-bit identifier mask mode                       |  10 |
|     | 1.1.3 CAN sends unexpected messages in case of narrow pulse disturbance on BS2                        |  11 |
|     | 1.1.4 Unable to cancel mailbox transmit command when CAN bus disconnected                             |  12 |
| 1.2 | DMAMUX                                                                                                |  13 |
|     | 1.2.1 Setting EVTGEN bit for DMAMUX synchronization                                                   |  13 |
| 1.3 | EDMA                                                                                                  |  13 |
|     | 1.3.1 Preemption priority between data streams failed in EDMA linked list mode                        |  13 |
| 1.4 | I2S                                                                                                   |  13 |
|     | 1.4.1 I2S communication failed when SPI TI mode and divided-by-3 frequency are both enabled           |  13 |
|     | 1.4.2 First data received is misaligned in I2S PCM standard long frame receive-only mode              |  14 |
|     | 1.4.3 UDR flag is set mistakenly in I2S slave transmission mode and discontinuous communication state |  14 |
|     | 1.4.4 Data reception error when I2S 24-bit data is packed into 32-bit format                          |  14 |
| 1.5 | PWC                                                                                                   |  15 |
|     | 1.5.1 Unable to wakeup Deepsleep mode after AHB frequency division                                    |  15 |
|     | 1.5.2 Unable to select system clock source after waking up Deepsleep mode                             |  15 |
|     | 1.5.3 SWEF flag is set when standby-mode wakeup pin is enabled                                        |  15 |
|     | 1.5.4 Precautions on LDO usage (internal voltage regulator)                                           |  16 |
|     | 1.5.5 Entering Deepsleep mode during DMA/EDMA transfer causes data transfer error                     |  16 |
|     | 1.5.6 Unable to configure system clock after Deepsleep mode wakeup                                    |  18 |
|     | 1.5.7 VBAT powered domain register power-on reset failure                                             |  18 |
|     | 1.5.8 LEXT fails to vibrate when both VBAT and VDD powered-on under 3ms/V                             |  19 |
| 1.6 | SDRAM                                                                                                 |  20 |
|     | 1.6.1 SDRAM read error in burst read mode                                                             |  20 |
|     | 1.6.2 SDRAM low-power mode usage limitation                                                           |  20 |
|     | 1.6.3 SDRAM and other XMC static memory usage limitations                                             |  20 |
|     | 1.7 SPI                                                                                               |  21 |

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p3_pic1.png)

Logo

| 1.7.1   | CS pulse flag is set in SPI slave TI mode                                  |   21 |
|---------|----------------------------------------------------------------------------|------|
| 1.7.2   | CS failing edge not synchronized in SPI slave hardware CS mode             |   21 |
| 1.7.3   | Unable to clear data reception transfer DMA request by reading DT register |   21 |
| 1.8     | QSPI                                                                       |   22 |
| 1.8.1   | QSPI address read error when QSPI not initialized as an XIP port           |   22 |
| 1.8.2   | Counter error in QSPI XIP port D mode write configuration                  |   22 |
| 1.8.3   | QSPI Cache usage limitations                                               |   22 |
| 1.8.4   | QSPI clock polarity selection limitation                                   |   23 |
| 1.8.5   | DMA P2M mode usage limitation in QSPI command port mode                    |   23 |
| 1.8.6   | Excess dummy clock sent after read operation in QSPI command port mode     |   23 |
| 1.8.7   | CS line keeps low when QSPI in XIP port D mode                             |   23 |
| 1.9     | USART                                                                      |   24 |
| 1.9.1   | USART ROERR flag is false set                                              |   24 |
| 1.10    | TMR                                                                        |   24 |
| 1.10.1  | How to clear TMR-triggered DMA request                                     |   24 |
| 1.10.2  | TMR overrun in encoder mode counter                                        |   24 |
| 1.10.3  | Break input failed when TMREN=0                                            |   25 |
| 1.11    | ERTC                                                                       |   25 |
| 1.11.1  | Writing ERTC holds APB for 4 ERTC clock cycles                             |   25 |
| 1.12    | FLASH                                                                      |   26 |
| 1.12.1  | UID or F_SIZE register read error during erase operation                   |   26 |
| 1.13    | CRM                                                                        |   26 |
| 1.13.1  | Modify HICK_TO_SCLK and HICKDIV bits simultaneously causes program error   |   26 |
| 1.13.2  | Do not modify HICKDIV when PLL enabled and HICK as PLL clock source        |   27 |
| 2       | Revision code on device marking                                            |   28 |
| 3       | Document revision history                                                  |   29 |

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p4_pic1.png)

Logo

## List of tables

| Table 1. Device identification         |   1 |
|----------------------------------------|-----|
| Table 2. Device summary                |   1 |
| Table 2. Summary of device limitations |   5 |
| Table 4. Document revision history     |  29 |

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p5_pic1.png)

Logo

## AT32F435/437 Device Limitations

## 1 AT32F435/437 device limitations

Table 3 gives a list of limitations that have been identified so far on the AT32F435/437 devices.

Table 3. Summary of device limitations

| Section    | Description                                                                                            | Revision A   | Revision B   |
|------------|--------------------------------------------------------------------------------------------------------|--------------|--------------|
| 1.1 CAN    | 1.1.1 Bit stuffing error causes the next data out-of-order during CAN communication.                   | Fail         | Fixed        |
| 1.1 CAN    | 1.1.2 Unable to filter RTR bit of standard frame in 32-bit identifier mask mode.                       | Fail         | Fixed        |
| 1.1 CAN    | 1.1.3 CAN sends unexpected messages in case of narrow pulse disturbance on BS2.                        | Fail         | Fixed        |
| 1.1 CAN    | 1.1.4 Unable to cancel mailbox transmit command when CAN bus disconnected                              | Fail         | Fail         |
| 1.2 DMAMUX | 1.2.1 Setting EVTGEN bit for DMAMUX synchronization.                                                   | Fail         | Fail         |
| 1.3 EDMA   | 1.3.1 Preemption priority between data streams failed in EDMA linked list mode                         | Fail         | Fail         |
| 1.4 I2S    | 1.4.1 I2S communication failed when SPI TI mode and divided-by-3 frequency are both enabled.           | Fail         | Fail         |
| 1.4 I2S    | 1.4.2 First data received is misaligned in I2S PCM standard long frame receive-only mode.              | Fail         | Fail         |
| 1.4 I2S    | 1.4.3 UDR flag is set mistakenly in I2S slave transmission mode and discontinuous communication state. | Fail         | Fail         |
| 1.4 I2S    | 1.4.4 Data reception error when I2S 24-bit data is packed into 32-bit format.                          | Fail         | Fail         |
| 1.5 PWC    | 1.5.1 Unable to wakeup Deepsleep mode after AHB frequency division.                                    | Fail         | Fail         |
| 1.5 PWC    | 1.5.2 Unable to select system clock source after waking up Deepsleep mode                              | Fail         | Fixed        |
| 1.5 PWC    | 1.5.3 SWEF flag is set when standby-mode wakeup pin.                                                   | Fail         | Fail         |
| 1.5 PWC    | 1.5.4 Precautions on LDO usage (internal voltage regulator)                                            | Fail         | Fail         |
| 1.5 PWC    | 1.5.5 Entering Deepsleep mode during DMA/EDMA transfer causes data transfer error                      | Fail         | Fail         |
| 1.5 PWC    | 1.5.6 Unable to configure system clock after Deepsleep mode wakeup                                     | Fail         | Fail         |
| 1.5 PWC    | 1.5.7 VBAT powered domain register power-on reset failure                                              | Fail         | Fail         |
| 1.5 PWC    | 1.5.8 LEXT fails to vibrate when both VBAT and VDD powered-on under 3ms/V                              | Fail         | Fail         |
| 1.6 SDRAM  | 1.6.1 SDRAM read error in burst read mode.                                                             | Fail         | Fixed        |
| 1.6 SDRAM  | 1.6.2 SDRAM low-power mode usage limitation.                                                           | Fail         | Fail         |
| 1.6 SDRAM  | 1.6.3 SDRAM and other XMC static memory usage limitations.                                             | Fail         | Fixed(1)     |
| 1.7 SPI    | 1.7.1 CS pulse flag is set in SPI slave TI mode                                                        | Fail         | Fail         |
| 1.7 SPI    | 1.7.2 CS failing edge not synchronized in SPI slave hardware CS mode                                   | Fail         | Fail         |
| 1.7 SPI    | 1.7.3 Unable to clear data reception transfer DMA request by reading DT register                       | Fail         | Fail         |
| 1.7 SPI    | 1.8.1 QSPI address read error when QSPI not initialized as an XIP port                                 | Fail         | Fixed        |
| 1.7 SPI    | 1.8.2 Counter error in QSPI XIP port D mode write configuration                                        | Fail         | Fixed        |
| 1.7 SPI    | 1.8.3 QSPI Cache usage limitations                                                                     | Fail         | Fixed        |
| 1.8 QSPI   | 1.8.4 QSPI clock polarity selection limitation                                                         | Fail         | Fixed        |
| 1.8 QSPI   | 1.8.5 DMA P2M mode usage limitation in QSPI command port mode                                          | Fail         | Fail         |
| 1.8 QSPI   | 1.8.6 Excess dummy clock sent after read operation in QSPI command port mode                           | Fail         | Fail         |
| 1.8 QSPI   | 1.8.7 CS line keeps low when QSPI in XIP port D mode                                                   | Fail         | Fail         |
| 1.9 USART  | 1.9.1 USART ROERR flag is falsely set                                                                  | Fail         | Fixed        |
| 1.10 ADTVM | 1.10.1 How to clear TMR-triggered DMA request.                                                         | Fail         | Fixed        |
| 1.10 ADTVM | 1.10.2 TMR overrun in encoder mode counter.                                                            | Fail         | Fail         |
| 1.10 ADTVM | 1.10.3 Break input failed when TMREN=0                                                                 | Fail         | Fail         |

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p6_pic1.png)

Logo

## AT32F435/437 Device Limitations

| Section    | Description                                                                     | Revision A   | Revision B   |
|------------|---------------------------------------------------------------------------------|--------------|--------------|
| 1.11 ERTC  | 1.11.1 Writing ERTC holds APB for 4 ERTC clock cycles                           | Fail         | Fail         |
| 1.12 FLASH | 1.12.1 UID or F_SIZE register read error during erase operation                 | Fail         | Fail         |
| 1.13 CRM   | 1.13.1 Modify HICK_TO_SCLK and HICKDIV bits simultaneously causes program error | Fail         | Fail         |
| 1.13 CRM   | 1.13.2 Do not modify HICKDIV when PLL enabled and HICK as PLL clock source      | Fail         | Fail         |

(1) For Revision B, SDRAM, XMC PSRAM, NOR FLASH and SRAM can be used at the same time but it should be noted that SDRAM must be initialized before use and SDRAM cannot be set in Low-power mode. Other XMC static memories such as NAND and PC card cannot be used simultaneously.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p7_pic1.png)

Logo

## 1.1 CAN

## 1.1.1 Bit stuffing error causes the next data out-of-order during CAN communication

- Description:

If a bit stuffing error occurs in the data filed during CAN communication due to external disturbance, CAN will stop receiving the current data frame as expected and send an error to the bus. Under such circumstances, a misalignment will happen to the next data frame, but the subsequent data are able to return to normal automatically.

- Workaround:

## Method 1:

Enable the CAN error interrupt (its priority must be set very high) corresponding to the interrupt number in the CAN error type record. Once a bit stuffing error is detected, reset CAN (only need reset CAN registers and relevant GPIOs, without resetting NVIC), and re-initialize CAN in the CAN error interrupt functions.

This method applies to the scenario where a quick CAN initialization is required in order to ensure a quick resume of CAN communication and avoid excess CAN data losses. Take CAN1 as an example, its typical code as follows:

```
/* Enable CAN error interrupt corresponding to the last CAN error interrupt number and give very high priority */
  nvic_irq_enable(CAN1_SE_IRQn, 0x00, 0x00);
  can_interrupt_enable(CAN1, CAN_ETRIEN_INT, TRUE);
  can_interrupt_enable(CAN1, CAN_EOIEN_INT, TRUE);
/* Interrupt service functions */
void CAN1_SE_IRQHandler(void)
{
  __IO uint32_t err_index = 0;
  if(can_flag_get(CAN1,CAN_ETR_FLAG) != RESET)
{
  err_index = CAN1->ests & 0x70;
  can_flag_clear(CAN1, CAN_ETR_FLAGS);
  if(err_index == 0x00000010)
{
  can_reset(CAN1);
  /* Call CAN initialization function */
}
}
```

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p8_pic1.png)

Logo

## Notes:

- a) CAN error interrupts should be given as very high priority;
- b) As it takes some time to finish CAN initialization, CAN's inability to resume communication immediately when an error occurs may cause loss of data.

## Method 2:

Enable the CAN error interrupt (its priority must be set very high) corresponding to the interrupt number in the CAN error type record. Once a bit stuffing error is detected, reset CAN (only need reset CAN registers and relevant GPIOs, without resetting NVIC), record the reset event, and re-initialize CAN in other low-priority interrupts or main functions.

This method applies to the scenario where the CAN communication is unable to resume in time, but the CAN re-initialization must be performed in order not to affect other operations.

Take CAN1 as an example, its typical code as follows:

```
/*Enable CAN error interrupt corresponding to the last CAN error interrupt number and give very high priority*/
    nvic_irq_enable(CAN1_SE_IRQn, 0x00, 0x00);
    can_interrupt_enable(CAN1, CAN_ETRIEN_INT, TRUE);
    can_interrupt_enable(CAN1, CAN_EOIEN_INT, TRUE);
/* Interrupt service functions*/
__IO uint32_t can_reset_index = 0;
void CAN1_SE_IRQHandler(void)
{
__IO uint32_t err_index = 0;
if(can_flag_get(CAN1,CAN_ETR_FLAG) = RESET)
{
    err_index = CAN1->ests & 0x70;
    can_flag_clear(CAN1, CAN_ETR_FLAG);
    if(err_index == 0x00000010)
    {
        can_reset(CAN1);
        can_reset_index = 1;
    }
}
```

Then the application polls whether "can\_reset\_index" is set or not at the desired place (in main functions, say). If set, call the CAN initialization function.

## Notes:

- a) CAN error interrupts should be given as very high priority;
- b) As it takes some time to finish CAN initialization, CAN's inability to resume communication immediately when an error occurs may cause loss of data.

## Method 3:

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p9_pic1.png)

Logo

Enable the CAN error interrupt (its priority must be set very high) corresponding to the interrupt number in the CAN error type record. Once a bit stuffing error is detected, forcibly send an invalid message with a very-high-priority identifier.

This method applies to the scenario where one doesn't want to spend time on CAN reset, all message identifiers on CAN bus are known, and each CAN node receives messages in accordance with the identifier filtering conditions.

Take CAN1 as an example, its typical code as follows:

```
/*Forcibly send a frame of invalid message with a very-high-priority identifier*/
static void can_transmit_data(void)
{
    uint8_t transmit_mailbox;
    can_tx_message_type tx_message_struct;
    tx_message_struct.standard_id = 0x0;
    tx_message_struct.extended_id = 0x0;
    tx_message_struct.id_type = CAN_ID_STANDARD;
    tx_message_struct.frame_type = CAN_TFT_DATA;
    tx_message_struct.dlc = 8;
    tx_message_struct.data[0] = 0x00;
    tx_message_struct.data[1] = 0x00;
    tx_message_struct.data[2] = 0x00;
    tx_message_struct.data[3] = 0x00;
    tx_message_struct.data[4] = 0x00;
    tx_message_struct.data[5] = 0x00;
    tx_message_struct.data[6] = 0x00;
    tx_message_struct.data[7] = 0x00;
    can_message_transmit(CAN1, &tx_message_struct);
}

/* Enable CAN error interrupt corresponding to the last CAN error interrupt number and give very high priority */
nvic_irq_enable(CAN1_SE_IRQn, 0x00, 0x00);
    can_interrupt_enable(CAN1, CAN_ETRIEN_INT, TRUE);
    can_interrupt_enable(CAN1, CAN_EOIEN_INT, TRUE);
/* Interrupt service functions*/
void CAN1_SE_IRQHandler(void)
{
    __IO uint32_t err_index = 0;
    if(can_flag_get(CAN1, CAN_ETR_FLAG) != RESET)
{
    err_index = CAN1->ests & 0x70;
```

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p10_pic1.png)

Logo

```
can_flag_clear(CAN1, CAN_ETR_FLAG);
if(err_index == 0x00000010)
{
    can_transmit_data;
}
}
}
```

## Notes:

- a) CAN error interrupts should be given as very high priority;
- b) This method is only applicable to the scenario where the transmit FIFO priority is determined by message identifiers;
- c) The identifier of the invalid message in this method is changeable. But its priority must be given the highest among the CAN bus, and it cannot be received as a normal message by other nodes.
- d) The invalid message may be a remote frame with no payload.
- e) If there is a need for data transmission via nodes, it is necessary to first cancel the message to send in the mailbox before being able to send the invalid message
- f) This method is not applicable when the bus is in poor conditions as they are likely to lead to node passive error status

- Revision record: This issue is fixed in Revision B.

## 1.1.2 Unable to filter RTR bit of standard frame in 32-bit identifier mask mode

- Description:

When the CAN filter mode is configured in 32-bit identifier mask mode, the RTR bit (remote frame identifier) cannot be filtered effectively during a standard frame filtering.

When the following conditions are present, follow the "Workaround" to solve this problem:

1. Select 32-bit wide identifier mask mode
2. Filter standard frames but not expect to receive remote frames passing through filter Workaround:

Method 1: By software. When filtering a standard frame in 32-bit wide identifier mask mode, the software is used to get the status of the RTR bit (remote frame identifier) and decide if this frame of message is of interest. For example:

```
void CAN1_RX0_IRQHandler(void)
{
    can_rx_message_type rx_message_struct;
    if(can_flag_get(CAN1,CAN_RF0MN_FLAG) != RESET)
{
    can_message_receive(CAN1, CAN_RX_FIFO0, &rx_message_struct);
    /* only store the data frame, discard the remote frame */
    if((rx_message_struct.id_type == CAN_ID_STANDARD) && (rx_message_struct.frame_type == CAN_TFT_DATA))
{
```

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p11_pic1.png)

Logo

```
/* user store the receive data */ } }
```

Method 2: Use other filtering mode according to actual needs, such as, 32-bit wide identifier list mode, 16-bit wide identifier mask mode or 16-bit wide identifier list mode.

- Revision record:

This issue is fixed in Revision B.

## 1.1.3 CAN sends unexpected messages in case of narrow pulse disturbance on BS2

- Description:

In case of a large amount of narrow pulses (pulse width less than 1tp) on CAN bus, the CAN nodes are likely to send unexpected messages, for instance, a data frame is sent as a remote frame, a standard frame as an extended one, or data phase error occurs.

- Workaround:

Configure synchronization width RSAW = BTS2 segment width to avoid unexpected errors.

It should be noted that after RSAW = BTS2 is asserted, the CAN bus communication speed is lowered when there is a lot of disturbance on CAN bus.

```
static void can_configuration(void)
{
    ...

    /* can baudrate, set baudrate = polk/(baudrate_div *(3 + bts1_size + bts2_size)) */
    can_baudrate_struct.baudrate_div = 12;
    can_baudrate_struct.rsw_size = CAN_RSAW_3TQ;
    can_baudrate_struct.bts1_size = CAN_BTS1_8TQ;
    can_baudrate_struct.bts2_size = CAN_BTS2_3TQ;

    ...
}
```

- Revision record:

This issue is fixed in Revision B.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p12_pic1.png)

Logo

## 1.1.4 Unable to cancel mailbox transmit command when CAN bus disconnected

- Description:

As a node for data transmission, if the following two conditions are true for CAN, it is impossible to clear or cancel a transmit command in a mailbox within CAN error passive interrupt, causing that the to-be-sent message command has not really been canceled during CAN bus disconnection period, and such message would be retransmitted after CAN bus communication resumes.

- 1. CAN bus (CANH/L) is disconnected deliberately or due to an abnormal condition
- 2. Automatic retransmission feature is enabled

- Workaround:

Enable CAN error passive interrupt and disable its automatic retransmission before re-enabling automatic retransmission in the message transmit function, as shown below:

- 1) Enable error passive interrupt during CAN initialization

```c
nvic_irq_enable(CAN1_SE_IRQn, 0x00, 0x00); can_interrupt_enable(CAN1, CAN_EPIEN_INT, TRUE); can_interrupt_enable(CAN1, CAN_EOIEN_INT, TRUE);
```

- 2) Disable automatic transmission feature in CAN error passive interrupt function

```c
void CAN1_SE_IRQHandler(void) { if(can_flag_get(CAN1,CAN_EPF_FLAG) != RESET) { CAN1->mctrl |= (uint32_t)(1<<4); can_flag_clear(CAN1, CAN_EPF_FLAG); } }
```

- 3) Re-enable automatic transmission feature in CAN message transmit function

```c
CAN1->mctrl &= (uint32_t)-(1<<4);
```

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p13_pic1.png)

Logo

## 1.2 DMAMUX

## 1.2.1 Setting EVTGEN bit for DMAMUX synchronization

- Description:

To implement DMAMUX synchronization, the EVTGEN must be set to 1 in addition to SYCEN=1, otherwise, the synchronization signal will not take effect.

- Workaround:

Set the EVTGEN bit when configuring synchronization by software.

- Revision record:

None.

## 1.3 EDMA

## 1.3.1 Preemption priority between data streams failed in EDMA linked list mode

- Description:

When more than two data streams are configured in linked list transfer mode, the preemption priority between data streams becomes ineffective

- Workaround:

None.

- Revision record:

None.

## 1.4 I2S

## 1.4.1 I2S communication failed when SPI TI mode and divided-by-3 frequency are both enabled

- Description:

When the divided-by-3 frequency factor and SPI TI mode are both enabled, I2S communication error will occur.

- Workaround:

This is an improper operation, because neither SPI TI mode nor divided-by-3 frequency is applicable to I2S. They must not be enabled in I2S applications.

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p14_pic1.png)

Logo

## 1.4.2 First data received is misaligned in I2S PCM standard long frame receive-only mode

- Description:

When the following three conditions are present for I2S, the first data received will be misaligned, but the subsequent data can return to normal.

The three conditions are as follows:

- 1. Set PCM long frame standard receive-only mode
- 2. I2SCPOL = 0
- 3. SCK remains high before I2S enable
- Workaround:

Pull up or pull down the SCK pin externally or internally, depending on the I2SCLKPOL configuration.

- Revision record:
- None.

## 1.4.3 UDR flag is set mistakenly in I2S slave transmission mode and discontinuous communication state

- Description:

In I2S slave transmission mode, the UDR flag is set incorrectly in discontinuous communication state, even if data have been written before the start of communication.

- Workaround:

For the sake of continuous communication, it is recommended to use DMA or interrupts for fast data transfer in I2S slave transmission mode according to the protocols.

- Revision record:

None.

## 1.4.4 Data reception error when I2S 24-bit data is packed into 32-bit format

- Description:

When the I2S 24-bit data is packed into the 32-bit frame format, the remaining 8 invalid CLK data will be received by the receiver as normal data.

- Workaround:

Method 1: Both the receiver and transmitter use the same way of packing 24-bit data into 32-bit format.

Method 2: Use software to discard these 8 invalid CLK data in this frame format.

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p15_pic1.png)

Logo

## 1.5 PWC

## 1.5.1 Unable to wakeup Deepsleep mode after AHB frequency division

- Description:

After the AHB frequency division is configured, it is impossible to wake up Deepsleep mode by any one wakeup source.

- Workaround:

Do not divide AHB frequency in Deepsleep mode.

Cancel AHB frequency division before entering Deepsleep mode, and then configure the desired AHB frequency after wakeup.

- Revision record:

None.

## 1.5.2 Unable to select system clock source after waking up Deepsleep mode

- Description:

When DBG\_DEEPSLEEP = 0, if a wake-up source occurs while the device is entering Deepsleep mode, after Deepsleep wakeup, the system clock may fail to switch back to HEXT or PLL clock source.

- Workaround:

After waking up from Deepsleep mode, wait around 3 LICK clock cycles before starting system clock configuration.

- Revision record:

This issue is fixed in Revision B.

## 1.5.3 SWEF flag is set when standby-mode wakeup pin is enabled

- Description:

Before being enabled, if the wakeup pin is used as a GPIO push-pull output (high) or pull-up input, a SWEF flag will be set immediately once the pin is enabled.

- Workaround:

If the wakeup pin was used as a GPIO before, it needs to be re-initialized to pull-down input or analog input before being enabled. For example:

```
gpio_init_type gpio_init_struct;
/* enable the wakeup pin clock */
crm_periph_clock_enable(CRM_GPIOA_PERIPH_CLOCK, TRUE);
/* set default parameter */
gpio_default_para_init(&gpio_init_struct);
/* configure wakeup pin as input with pull-down */
gpio_init_struct.gpio_drive_strength = GPIO_DRIVE_STRENGTH_STRONGER;
gpio_init_struct.gpio_out_type = GPIO_OUTPUT_PUSH_PULL;
gpio_init_struct.gpio_mode = GPIO_MODE_INPUT;
gpio_init_struct.gpio_pins = GPIO_PINS_0;
```

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p16_pic1.png)

Logo

```
gpio_init_struct.gpio_pull = GPIO_PULL_DOWN;
gpio_init(GPIOA, &gpio_init_struct);
/* enable wakeup pin1-pa0 */
pwc_wakeup_pin_enable(PWC_WAKEUP_PIN_1, TRUE);
```

- Revision record:

None.

## 1.5.4 Precautions on LDO usage (internal voltage regulator)

- Description:

The LDO output voltage can be adjusted to reduce overall power consumption, but the following two points should be noted:

1. After configuring the LDO, the software must wait 5 LICK clock cycles before disabling PWC clock
2. The interval time between two LDO configurations must be greater than 5 LICK clock cycles

- Workaround: execute the following code after adjusting LDO output voltage

```
pwc_ldo_output_voltage_set(PWC_LDO_OUTPUT_1V2); //<this command takes at least two LICK cycles
crm_sysclk_switch_status_get();//<perform an access to SBUS
for (delay_index = 0; delay_index < 80; delay_index++) //<software delay advice at 8MHz
{
__ISB();
}
/* disable PWC clock, enter sleep mode, enter deepsleep mode, initiate the second LDO configuration operation*/
```

- Revision record:

None.

## 1.5.5 Entering Deepsleep mode during DMA/EDMA transfer causes data transfer error

- Description:

Executing Deepsleep command during DMA/EDMA transfer period may cause DMA/EDMA to transfer one corrupted data item upon wake-up from Deepsleepeep mode.

- Workaround:

Disable DMA/EDMA before Deepsleep mode entry, and then enable it after waking up from Deepsleepeep mode. See below:

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p17_pic1.png)

Logo

/* disable dma channel */

dma\_channel\_enable(DMAx\_CHANNEL, FALSE);

/* enter deep sleep mode */

pwc\_deep\_sleep\_mode\_enter(PWC\_DEEP\_SLEEP\_ENTER\_WFI);

/* enable dma channel */

dma\_channel\_enable(DMAx\_CHANNEL, TRUE);

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p18_pic1.png)

Logo

## AT32F435/437 Device Limitations

## 1.5.6 Unable to configure system clock after Deepsleep mode wakeup

## ● Description:

If the following three conditions are true, they are likely to result in failure in system clock configuration after Deepsleep mode wakeup, that is, HEXT or PLL enable command cannot be activated.

Condition 1: DBG\_DEEPSLEEP = 1

Condition 2: attempt to wake up from Deepsleep mode at the transit moment during which the system is in the process of entering Deepsleep mode. In other words, attempt to wake up Deepsleep mode within three LICK cycles after Deepsleep mode entry command being executed.

Condition 3: Configure system clock (enable HEXT, PLL) immediately after Deepsleep mode wakeup.

## ● Workaround:

After waking up from Deepsleep mode, wait around 3 LICK clock cycles before starting system clock configuration.

## ● Revision record:

None.

## 1.5.7 VBAT powered domain register power-on reset failure

## ● Description:

If the two following conditions are true, they are likely to result in power-on reset failure in VBAT powered domain register and thus lead to uncertainty in its content.

Condition 1: VDD is tied to VBAT

Condition 2: VDD does not drop below 0.1V before power on a second time

## ● Workaround:

Check the PORRSTF bit in the CRM\_CTRLSTS register. If the PORRSTF bit is set, the user needs to reset VBAB (by writing "1" and then "0" to the BPDRST bit in the CRM\_BPDC register), and re-initialize VBAT register before clearing the PORRSTF bit.

## ● Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p19_pic1.png)

Logo

## 1.5.8 LEXT fails to vibrate when both V\_{BAT} and V\_{DD} powered-on under 3ms/V

- Description:

When the following conditions are true, LEXT may not be able to vibrate after enabled.

Condition 1: $V_{DD}$ is tied to $V_{BAT}$ , or both are powered on at the same rate

Condition 2: $V_{DD}$ and $V_{BAT}$ are powered on under 3ms/V

- Workaround:

Enabled PVM and use it to judge if power voltage is higher than 2.6V. When more than 2.6V is detected, check the PORRSTF (power-on reset flag) in the CRM\_CTRLSTS register, and perform a system reset if PORRSTF is set. After that, clear the PORRSTF bit.

It is recommended to execute the reference code below before the start of clock initialization.

```
int main(void)
{
    cmr_periph_clock_enable(CRM_PWC_PERIPH_CLOCK, TRUE);
    pwc_pvm_level_select(PWC_PVM_VOLTAGE_2V6);
    pwc_power_voltage_monitor_enable(TRUE);
    while(pwc_flag_get(PWC_PVM_OUTPUT_FLAG)==SET);
    if((CRM->ctrls_bit.porrst == SET) && (CRM->ctrls_bit.swrstf == RESET))
    {
        NVIC_SystemReset();
    }
    cmr_flag_clear(CRM_ALL_RESET_FLAG);
    ...
    system_clock_config();
    ...
    ...
}
```

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p20_pic1.png)

Logo

## 1.6 SDRAM

## 1.6.1 SDRAM read error in burst read mode

- Description:

When the SDRAM controller's BSTR (burst read) bit is enabled, data read from SDRAM may be incorrect.

- Workaround:

Do not enable BSTP (Burst Read) when using SDRAM.

- Revision record:

This issue is fixed in Revision B.

## 1.6.2 SDRAM low-power mode usage limitation

- Description:

When SDRAM is configured in self-refresh or power-down mode, read/write operation to SDRAM device while SDRAM is entering low-power mode may not be executed.

- Workaround:

Do not read/write from/to SDRAM when the self-refresh or power-down mode is being entered.

After self-refresh or power-down command is sent, it is necessary to ensure that the SDRAM status has switched successfully to self-refresh/power-down mode (by reading SDRAM\_STS register), and wait until the BUSY bit becomes 0 before reading/writing SDRAM.

- Revision record:

None.

## 1.6.3 SDRAM and other XMC static memory usage limitations

- Description:

It is not allowed to access SRAM and other XMC static memories simultaneously.

- Workaround:

If there is a need to use SDRAM and other XMC static memories at the same time, it is recommended to use PSRAM or SRAM extension for such purposes.

- Revision record:

For Revision B, SDRAM, XMC PSRAM, NOR FLASH and SRAM can be used at the same time but it should be noted that SDRAM must be initialized before such use and SDRAM cannot be set in Low-power mode. Other XMC static memories such as NAND and PC card cannot be used simultaneously.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p21_pic1.png)

Logo

## 1.7 SPI

## 1.7.1 CS pulse flag is set in SPI slave TI mode

- Description:

In SPI slave TI mode, if CS and SCK pins are disturbed while SPI is not enabled, a frame format error will happen and an error interrupt is generated.

- Workaround:

Enable or disable TI mode and SPI simultaneously.

- Revision record:

None.

## 1.7.2 CS failing edge not synchronized in SPI slave hardware CS mode

- Description:

In SPI slave hardware CS mode (non TI mode), the initial CLK synchronization for data transfer is not performed at each CS falling edge.

- Workaround:

Solution A: Strictly control the slave CS line, and pull high the CS line as soon as the communication is complete.

Solution B: Enable CRC check. Once a CRC error is detected, reset SPI and restart handshake communication.

- Revision record:

None.

## 1.7.3 Unable to clear data reception transfer DMA request by reading DT register

- Description:

Example: in SPI full-duplex Tx/Rx mode, the DMA transfer request for invalid data reception that is set during SPI transmission cannot be cleared by reading DT register.

- Workaround:

When the DMA channel corresponding to SPI reception is disabled, use SPI disable command rather than reading DT register, and then enable SPI at a point where you want to start communication.

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p22_pic1.png)

Logo

## 1.8 QSPI

## 1.8.1 QSPI address read error when QSPI not initialized as an XIP port

- Description:

When the QSPI is not initialized as an XIP port, reading QSPI addresses through memory read operation or debug mode will result in program getting stuck.

- Workaround:

Do not read QSPI addresses when the QSPI is not yet be initialized as an XIP port.

- Revision record:

This issue is fixed in Revision B.

## 1.8.2 Counter error in QSPI XIP port D mode write configuration

- Description 1:

If the following two conditions are true for QSPI, they are likely to cause failure in XIPW\_DCNT, equivalent to setting XIPW\_DCNT=1, and thus the efficiency of QSPI write operation will be reduced compared with its expected values.

The two conditions are as follows:

1. QSPI is initialized as an XIP endpoint
2. Select mode D when it comes to write mode configuration

- Workaround:

Use mode T whenever possible. If mode D must be used, its effect on write operation performance should be taken into account.

- Revision record:

This issue is fixed in Revision B.

## 1.8.3 QSPI Cache usage limitations

- Description:

QSPI Cache is an enhanced feature of XIP port. This feature is enabled or disabled through the BYPASSC bit of the XIP CMD\_W3 register. (It is enabled by default. Setting BYPASSC=1 disables it).

This Cache feature is subject to usage limitations (as follows). Violating the restriction conditions may result in unexpected results.

- Workaround:

Condition 1: It is used for XIP Read only (extend external Flash)

Condition 2: It is used for XIP T mode only (Set XIPR\_SEL bit to 1)

- Revision record:

The aforementioned condition 2 is fixed in Revision B.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p23_pic1.png)

Logo

## 1.8.4 QSPI clock polarity selection limitation

- Description:

When the division value of CLKDIV is set to divided-by 2, 4, 6 or 8, it is possible to configure SCK output as mode 0 or mode 3 through the SCKMODE bit.

When the division value of CLKDIV is divided-by 3, 5, 10 or 12, SCKMODE bit is inactive and the actual SCK output is mode 0.

- Workaround:

None

- Revision record:

This issue is fixed in Revision B.

## 1.8.5 DMA P2M mode usage limitation in QSPI command port mode

- Description:

When QSPI is configured in command port mode, the use of DMA P2M mode for data transfer is subject to restrictions as follows.

- Workaround:

When QSPI is in the command port mode, to enable DMA P2M data transfer mode, the MSIZE must select words, and data size must be a multiple of 4.

- Revision record:

None.

## 1.8.6 Excess dummy clock sent after read operation in QSPI command port mode

- Description:

When QSPI is configured in command port mode, an additional dummy clock will be sent after the completion of read operation, which has no impact on applications in most cases.

- Workaround:

None.

- Revision record:

None.

## 1.8.7 CS line keeps low when QSPI in XIP port D mode

- Description:

When QSPI is configure in XIP port D mode, the CS line may remain low in idle state following the read operation, which may result in failure in QSPI SRAM's internal refreshing mechanism and thus lead to data error.

- Workaround:

Method 1: Configure XIP port as T mode

Method 2: If XIP port D mode is configured, set the XIPR\_DCNT value to no more than 0x20 in the XIP CMD\_W2 register.

- Revision record:

None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p24_pic1.png)

Logo

## 1.9 USART

## 1.9.1 USART ROERR flag is falsely set

- Description:

As a receiver, if a low level on the RX line is detected during the STOP bit period and a Start bit is detected as a result, the ROERR flag will be set. This causes a false ROERR flag when the transmitter's baud rate is set too high and consecutive data is being transmitted.

- Workaround:

Do not use ROERR flag to determine whether data received has overflowed, and do not enable error interrupt ERRIEN when the USART receives data via DMA.

- Revision record:

This issue is fixed in Revision B.

## 1.10 TMR

## 1.10.1 How to clear TMR-triggered DMA request

- Description:

TMR-induced DMA request cannot be cleared by resetting/setting the corresponding DMA request enable bits in the TMRx\_IDEN register.

- Workaround:

Before starting a DMA transfer, reset TMR (reset the TMR's CRM clock) and then initialize TMR to clear pending DMA requests.

- Revision record:

This issue is fixed in Revision B.

## 1.10.2 TMR overrun in encoder mode counter

- Description:

Problem 1:

In encoder mode counter, if the counter counts back and forth between 0 and PR, the OVFIF bit of the TMR will not be set either at an overflow or underflow event

Problem 2:

In downcounter mode, if the counting direction is being changed while the PR counter value is reached, this will cause the counter value to change to PR+1; In upcounter mode, if the counting direction is being changed while "0" counter value is reached, this may cause the counter value to change to 0xFFFF.

The invalid counter value is held for only one timer clock (this phenomenon does not exist when PR=0xFFFF).

- Workaround:

For problem 1: there are two workarounds as follows:

Option 1: Configure the C3IF and C4IF channels of the encounter TMR as output modes, set C3DT = AR, and C4DT = 0, and enable C3IF and C4IF interrupts.

In the interrupt handler, if "C3IF event &amp; downcounting" condition is detected, an underflow event has occurred;

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p25_pic1.png)

Logo

## AT32F435/437 Device Limitations

In the interrupt handler, if "C4IF event &amp; upcounting" condition is detected, an overflow event has occurred.

This method has a limitation: If the encoder input signal frequency is too high, interrupts will be entered repeatedly and handled by software which may not keep up with the input rate. This approach is suitable only when the external input signal frequency of the encoder is not too high.

Option 2:

Use a TMR with enhanced mode (the counter can be extended from 16-bit to 32-bit width) in order to extend the counting range for encoder up/down detection, and set the initial value of the counter to PR/2 to avoid timer overflow.

This method has a limitation: since the counter range is finite, continuous rotation in one direction will eventually cause an overflow. This approach is suitable only when the encoder's back-and-forth (up/down) rotation stays within a limited range.

For problem 2:

When the software reads the counter value, if the value equals "PR+1" or "0xFFFF", discard it and perform a new read; meanwhile enable the encoder input channel 1 and channel 2 filter.

- Revision record:

None.

## 1.10.3 Break input failed when TMREN=0

- Description:

When TMREN=0 (timer is disabled), break input is inactive, making it unable to trigger break event or interrupt.

Example: in single-pulse mode, TMREN is automatically cleared at the end of one-cycle counting. At this point, the break input is masked due to the reason above, causing the output enable bit (OEN) to remain uncleared and the break flag unable to be set.

- Workaround:

None.

- Revision record:

None.

## 1.11 ERTC

## 1.11.1 Writing ERTC holds APB for 4 ERTC clock cycles

- Description:

Writing the ERTC register takes approximately four ERTC CLK clock cycles to synchronize with the battery powered domain. During this process, APB1 bus c, causing DMA transfer on APB1 to be paused. Once the operation completes, APB1 is released and DMA transfer resumes.

- Workaround:

After ERTC initialization, while meeting the ERTC usage requirements, reduce the write times to ERTC registers to minimize the impact on system applications.

- Revision record: None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p26_pic1.png)

Logo

## 1.12 FLASH

## 1.12.1 UID or F\_SIZE register read error during erase operation

- Description:

Reading UID or F\_SIZE registers below during Flash erase operation can corrupt CPU instruction fetches, resulting in exceptions such as hardfault.

| Table 1-5 List of abbreviations for registers - Register abbr.a   | Table 1-5 List of abbreviations for registers - Base address   | Table 1-5 List of abbreviations for registers - Reset value   | Table 1-5 List of abbreviations for registers - a   |
|-------------------------------------------------------------------|----------------------------------------------------------------|---------------------------------------------------------------|-----------------------------------------------------|
| F_SIZE                                                            | 0x1FFF F7E0                                                    | 0xXXXXX                                                       | a                                                   |
| UID[31: 0]                                                        | 0x1FFF F7E8                                                    | 0xXXXXX XXXXX                                                 | a                                                   |
| UID[63: 32]                                                       | 0x1FFF F7EC                                                    | 0xXXXXX XXXXX                                                 | a                                                   |
| UID[95: 64]                                                       | 0x1FFF F7F0                                                    | 0xXXXXX XXXXX                                                 | a                                                   |

- Workaround:

Method 1: obtain the values of UID or F\_SIZE registers during program initialization period and store them as variables, and then call them if needed, see code below:

```
uint32_t uid_buf[3] ={0};
uint32_t fsize = 0;

uid_buf[0] = *(uint32_*)0x1FFF7E8;
uid_buf[1] = *(uint32_*)0x1FFF7EC;
uid_buf[2] = *(uint32_*)0x1FFF7F0;
fsize = *(uint32_*)0x1FFF7E0;
```

Method 2: disable interrupts prior to Flash erase operation to avoid UID or F\_SIZE registers being read within interrupts, and then re-enable interrupts after the completion of erase session.

```
__disable_irq();
/* call erase function to start erasing*/
enable_irq();
```

- Revision record: None.

## 1.13 CRM

## 1.13.1 Modify HICK\_TO\_SCLK and HICKDIV bits simultaneously causes program error

- Description:

During clock configuration process, modifying the HICK\_TO\_SCLK and HICKDIV bits simultaneously in a single write operation may cause abnormal program execution.

- Workaround:

The HICK\_TO\_SCLK and HICKDIV must be modified in two separate write instructions. These two control bits must be written in the following order:

First ensure that HICK\_TO\_SCLK=1, followed by the \_\_ISB();

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p27_pic1.png)

Logo

## AT32F435/437 Device Limitations

Then modify the HICKDIV control bit, followed by the \_\_ISB();

Finally, program the HICK\_TO\_SCLKwith the target value, followed by the \_\_ISB().

For details on this, refer to the AT32F435\_437\_Firmware\_Library\_V2.2.5 and later versions in which the driver layer has incorporated this workaround.

Example code below:

```
CRM->misc1_bit.kick_to_sclk = 1;
__ISB();
CRM->misc1_bit.kickdiv = 0;
__ISB();
CRM->misc1 = 0;
__ISB();
```

- Revision record: None.

## 1.13.2 Do not modify HICKDIV when PLL enabled and HICK as PLL clock source

- Description:

When HICK is used as the PLL clock source, do not modify the HICKDIV while PLL is enabled, this behavior may cause abnormal program execution.

- Workaround:

When HICK is used to clock the PLL, do not change the HICKDIV bit while PLL is enabled.

- Revision record: None.

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p28_pic1.png)

Logo

## 2 Revision code on device marking

Figure 1 shows the location of the chip revision on the AT32F435/437 device marking, which refers to the first code "R" (revision code). For example, if "B" is shown in the "R" location, it means that the hardware version of this device is silicon "B".

Figure 1. Package label (top view)

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p28_pic2.png)

Electrical diagram

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p29_pic1.png)

Logo

## 3 Document revision history

Table 4. Document revision history

| Date       | Revision   | Changes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2021.9.30  | 2.0.0      | Initial release                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 2022.3.1   | 2.0.1      | 1. Added SDRAM low-power mode usage limitation. 2. Added SDRAM and other XMC static memory usage limitations. 3. Added Counter error in QSPI XIP port D mode write configuration 4. Added Unable to filter RTR bit of standard frame in 32-bit identifier mask mode.                                                                                                                                                                                                                             |
| 2022.3.30  | 2.0.2      | 1. Added SWEF flag is set when standby-mode wakeup pin. 2. Added QSPI Cache usage limitations                                                                                                                                                                                                                                                                                                                                                                                                    |
| 2022.04.15 | 2.0.3      | 1. Added CAN sends unexpected messages in case of narrow pulse disturbance on BS2. 2. Updated QSPI Cache usage limitations 3. Added First data received is misaligned in I2S PCM standard long frame receive-only mode. 4. Added UDR flag is set mistakenly in I2S slave transmission mode and discontinuous communication state. 5. Added Data reception error when I2S 24-bit data is packed into 32-bit format. 6. Added 1.7.2 CS failing edge not synchronized in SPI slave hardware CS mode |
| 2022.04.27 | 2.0.4      | 1. Modified the description of the section 1.8.3 QSPI Cache usage limitation 2. Added an example case in the 1.1.2 Unable to filter RTR bit of standard frame in 32-bit identifier mask mode 3. Added an example case in the 1.5.3 SWEF flag is set when standby-mode wakeup pin                                                                                                                                                                                                                 |
| 2022.08.15 | 2.0.5      | Updated 1.8.3 QSPI Cache usage limitation                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| 2022.08.23 | 2.0.6      | Added 1.6.3 SDRAM and other XMC static memory usage limitations                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| 2022.10.19 | 2.0.7      | Added 1.11.1 Writing ERT holds APB for 4 ERTC clock cycles Added 1.5.4 Precautions on LDO usage Added 1.8.5 QSPL clock polarity selection limitation                                                                                                                                                                                                                                                                                                                                             |
| 2023.03.09 | 2.0.8      | Added Table 1 Device identification                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 2023.08.03 | 2.0.9      | 1. Added 1.10.3 Break input failed when TMREN=0 2. Updated the descriptions of 1.1.1 Bit stuffing error causes the next data out- of-order during CAN communication 3. Added 1.1.4 Unable to cancel mailbox transmit command when CAN bus disconnected                                                                                                                                                                                                                                           |
| 2023.08.17 | 2.0.10     | 4. Added 1.8.5 DMA P2M mode usage limitation in QSPI command port mode 5. Added 1.8.6 Excess dummy clock sent after read operation in QSPI command port mode                                                                                                                                                                                                                                                                                                                                     |
| 2024.06.24 | 2.0.11     | 6. Updated the descriptions of 1.8.3 QSPI Cache usage limitations                                                                                                                                                                                                                                                                                                                                                                                                                                |
| 2024.07.12 | 2.0.12     | Added Section 1.12.1 UID or F_SIZE register read error during erase                                                                                                                                                                                                                                                                                                                                                                                                                              |
| 2024.12.05 | 2.0.13     | Added Section 1.8.7 CS line keeps low when QSPI in XIP port D mode Updated "Workaround" descriptions in Section 1.8.3 QSPI Cache usage limitations                                                                                                                                                                                                                                                                                                                                               |
| 2025.01.09 | 2.0.14     | 1. Updated "Method 3" descriptions in Section 1.1.1 Bit stuffing error causes                                                                                                                                                                                                                                                                                                                                                                                                                    |

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p30_pic1.png)

Logo

|            |        | the next data out-of-order during CAN communication 2. Updated descriptions in Section 1.5.6 Unable to configure system clock after Deepsleep wakeup 3. Added Section 1.5.7 VBAT powered domain register power-on reset failure   |
|------------|--------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 2025.04.23 | 2.0.15 | Added Section 1.5.8 LEXT fails to vibrate when both VBAT and VDD powered-on under 3ms/V                                                                                                                                           |
| 2026.04.14 | 2.0.16 | Because LDO 1.0V is not supported, the description "PWC_LDO_OUTPUT_1V0" in this document is changed to PWC_LDO_OUTPUT_1V2                                                                                                         |
| 2026.06.04 | 2.0.17 | 1. Added Section 1.13.1 Modify HICK_TO_SCLK and HICKDIV bits simultaneously causes program error 2. Added Section 1.13.2 Do not modify HICKDIV when PLL enabled and HICK as PLL clock source                                      |
| 2026.07.30 | 2.0.18 | Updated the description of Section 1.10.2 TMR overrun in encoder mode counter                                                                                                                                                     |

![figure](ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/p31_pic1.png)

Logo

## IMPORTANT NOTICE - PLEASE READ CAREFULLY

Purchasers are solely responsible for the selection and use of ARTERY's products and services, and ARTERY assumes no liability whatsoever relating to the choice, selection or use of the ARTERY products and services described herein

No license, express or implied, to any intellectual property rights is granted under this document. If any part of this document deals with any third party products or services, it shall not be deemed a license granted by ARTERY for the use of such third party products or services, or any intellectual property contained therein, or considered as a warranty regarding the use in any manner of such third party products or services or any intellectual property contained therein.

Unless otherwise specified in ARTERY's terms and conditions of sale, ARTERY provides no warranties, express or implied, regarding the use and/or sale of ARTERY products, including but not limited to any implied warranties of merchantability, fitness for a particular purpose (and their equivalents under the laws of any jurisdiction), or infringement on any patent, copyright or other intellectual property right.

Purchasers hereby agree that ARTERY's products are not designed or authorized for use in: (A) any application with special requirements of safety such as life support and active implantable device, or system with functional safety requirements; (B) any aircraft application; (C) any aerospace application or environment; (D) any weapon application, and/or (E) or other uses where the failure of the device or product could result in personal injury, death, property damage. Purchasers' unauthorized use of them in the aforementioned applications, even if with a written notice, is solely at purchasers' risk, and Purchasers are solely responsible for meeting all legal and regulatory requirements in such use.

Resale of ARTERY products with provisions different from the statements and/or technical characteristics stated in this document shall immediately void any warranty grant by ARTERY for ARTERY's products or services described herein and shall not create or expand any liability of ARTERY in any manner whatsoever.

© 2026 Artery Technology -All rights reserved
---

## Source notes
- Source: `Artery/ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN.pdf`
- Main text: Granite-Docling v2 500M (DocLang, docling-core); figures in `ES0003_AT32F435_437_Errata_Sheet_V2.0.18_EN_artifacts/`.
- Supplements below hold text the main extraction lacked: text-layer lines (pypdf) and OCR (glm-ocr) for pages with no text layer.

### Supplement page 1

~~~~text
F7E8) shows the revision code of the device. That is, the bit [6:4] at the address 0x1FFFF7F1
~~~~

### Supplement page 5

~~~~text
1.10 ADVTM
~~~~

### Supplement page 11

~~~~text
  /* can baudrate, set baudrate = pclk/(baudrate_div *(3 + bts1_size + bts2_size)) */
~~~~

### Supplement page 16

~~~~text
transfer one corrupted data item upon wake-up from Deepsleeep mode.
Deepsleeep mode. See below:
~~~~

### Supplement page 17

~~~~text
dma_channel_enable(DMAx_CHANNELy, FALSE);
dma_channel_enable(DMAx_CHANNELy, TRUE);
~~~~

### Supplement page 18

~~~~text
configuration after Deeepsleep mode wakeup, that is, HEXT or PLL enable command cannot
~~~~

### Supplement page 26

~~~~text
  uid_buf[0] = *(uint32_t*)0x1FFFF7E8;
  uid_buf[1] = *(uint32_t*)0x1FFFF7EC;
  uid_buf[2] = *(uint32_t*)0x1FFFF7F0;
  fsize = *(uint32_t*)0x1FFFF7E0;
~~~~

## Count supplement

Text-layer lines whose words the main text holds fewer times than the PDF (figure labels, repeated table cells).

### Count supplement page 1

~~~~text
Table 1. Device identification
~~~~

### Count supplement page 2

~~~~text
 UDR flag is set mistakenly in I2S slave transmission mode and discontinuous
 VBAT powered domain register power-on reset failure ............................................... 18
 LEXT fails to vibrate when both VBAT and VDD powered-on under 3ms/V .................. 19
~~~~

### Count supplement page 3

~~~~text
 USART ROERR flag is falsely set .............................................................................. 24
 ERTC ..................................................................................................................... 25
 CRM ....................................................................................................................... 26
 Modify HICK_TO_SCLK and HICKDIV bits simultaneously causes program error .. 26
~~~~

### Count supplement page 5

~~~~text
1.5.7 VBAT powered domain register power-on reset failure Fail Fail
1.5.8 LEXT fails to vibrate when both VBAT and VDD powered-on under 3ms/V Fail Fail
~~~~

### Count supplement page 11

~~~~text
Configure synchronization width RSAW = BTS2 segment width to avoid unexpected errors.
~~~~

### Count supplement page 18

~~~~text
Condition 1: VDD is tied to VBAT
Check the PORRSTF bit in the CRM_CTRLSTS register. If the PORRSTF bit is set, the user
~~~~

### Count supplement page 19

~~~~text
detected, check the PORRSTF (power-on reset flag) in the CRM_CTRLSTS register, and perform
~~~~
