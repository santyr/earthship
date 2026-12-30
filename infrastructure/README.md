# Instruments, computing and controls

HOME hosts local automation, measurement history and analysis. The owner describes a Lenovo ThinkCentre M90q Gen 5 Tiny with i7-14700, 16 GB RAM and 2 TB NVMe at the December baseline. Memory and storage upgrades are possibilities. Check installed hardware before sizing a workload.

| Layer | What it contributes |
|---|---|
| Weather station, rtl_433 and indoor sensors | Local conditions. Check time, units, reception gaps and sensor moves. |
| Hallway and north-wall temperatures | Air and thermal response proxies. A wall surface cannot directly measure the entire thermal mass. |
| ChirpStack and LoRaWAN | Existing local sensor integration including a reported T-Echo environmental node. Future water instruments need independent qualification. |
| OpenHAB and PostgreSQL | Current observations, deterministic automation and retained quantitative evidence |
| Earthship UI | Household state, weather and energy views, thermal forecasting and decision support on the wall tablet |

The household has also used Zigbee for light sensing. A light reading in lux cannot directly establish incident solar watts. Verify active sources before interpreting a series.

Future Dooya shade groups should use confirmed independent positions. Preview, command, acknowledgement and stopped position are different facts. Preserve manual choices and bedroom and bathroom privacy overrides. The four-zone plan grants no movement authority. See [decision coverage](https://github.com/santyr/earthship-ui/blob/main/docs/operations/decision-use-cases.md).
