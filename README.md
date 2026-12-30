# The Earthship

An off-grid home in Colorado collects sunlight in two ways. The windows heat the building directly. A photovoltaic array powers the household and charges batteries. Both depend on the same sky, and each has a different way of saving energy for later.

**First engineering study** · [Passive solar gain](energy/passive-solar.md) · [Overnight thermal potential](energy/thermal-storage.md) · [Field study](experiments/thermal-response.md)

On a clear winter solstice, the front glass could admit about **241 kWh of heat**. How much remains useful the next morning? This reference separates what the household has observed from what the physics suggests and what we still need to measure.

| System | December 2026 reference | Evidence |
|---|---|---|
| [Building and glazing](building/README.md) | Roughly 2,500 ft² floor area and 26 front windows | Owner report, 47.24 m² assumed clear aperture |
| [Climate and sunlight](climate/README.md) | 165° facing, 64.5° glass tilt | Site geometry and seasonal simulations |
| [Electrical power](energy/electrical.md) | 4.2 kW DC array, 20.48 kWh nominal battery | Electrical inventory |
| [Water](water/README.md) | 4,800 US gal nominal, about 3,600 usable | Tank inventory and household reserve assumption |
| [Monitoring and automation](infrastructure/README.md) | HOME, OpenHAB and local instruments | Reported systems and dated operating evidence |
| [Land and animals](ecology/README.md) | Colorado high country and the resident herd | Household observations and related work |

## How to use this record

- Start with the [system map and linked projects](ARCHITECTURE.md) for ownership and data flow.
- Read the [history](HISTORY.md) before comparing periods with different equipment.
- Review the [measurement backlog](maintenance/README.md) or inspect the [machine-readable physical inventory](data/physical.json).
- Follow the [contribution rules](AGENTS.md) when correcting a value or adding a study.

This public reference records physical facts and hypotheses. Live operation stays with the existing systems. Detailed location, raw telemetry, household routines and private construction records remain outside this repository.
