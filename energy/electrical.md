# Electricity and stored energy

The [Solar_PV system record](https://github.com/santyr/Solar_PV/blob/main/docs/architecture/current-system.md) owns the electrical inventory. This summary relates its measurements to the building.

| Component | Recorded configuration |
|---|---|
| Array | 12 Qcells modules × 350 W = 4.2 kW DC, 165° azimuth and 57.4° tilt |
| Power conversion | Schneider MPPT 60-150 and XW Pro 6848 |
| Storage | Four parallel Discover AES Rackmount 48-48-5120 modules, 400 Ah total, 20.48 kWh nominal |
| Integration | Discover LYNK II, Xanbus, Schneider Insight and OpenHAB |
| Distribution | Victron Lynx Power In M8. See Solar_PV for the status of subsequent work. |

The [array geometry](https://github.com/santyr/earthship-ui/blob/main/openhab/household-pv-system.json) differs from the windows by 7.1° of tilt. A common sunlight calculation can serve both. The [paired winter example](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/physical-models.md#4-improve-pv-generation-capture-and-battery-forecasts) estimates 24.4–25.4 kWh DC potential under two illustrative air temperatures and fixed wind. That is a modeled comparison with the [window study](passive-solar.md). Electricity and low-temperature heat are not interchangeable.

## What reaches the loads?

Separate potential generation, accepted controller input, DC output, battery-terminal energy, inverter AC delivery and the change in indicated charge. Curtailment near full can hide available PV. Even at a displayed 100%, positive terminal energy does not prove extra usable capacity.

The household uses 10% as a planning endpoint. From a full gauge this leaves a nominal 18.43 kWh span before conversion losses and operating limits. The independent measured warning at or below 12% has a different role. Neither number authorizes changes to equipment. Judge recovery by the earliest shortfall and overnight minimum as well as the final charge. See [meter boundaries](https://github.com/santyr/Solar_PV/blob/main/docs/operations/pv-forecasting.md).
