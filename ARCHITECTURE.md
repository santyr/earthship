# Where each fact belongs

This repository records the building, physical capabilities and evidence for changes. A steward should be able to understand the house when every service is offline.

```mermaid
flowchart TD
    sunlight["Available sunlight"] --> glass["Front glazing"]
    sunlight --> panels["PV modules"]
    glass --> mass["Indoor air and thermal mass"]
    panels --> dc["Controller and DC bus"]
    battery["Battery"] <--> dc
    dc --> ac["Inverter and household loads"]
    ac --> pump["Water pump"]
    rain["Roof collection"] --> tanks["Cisterns"]
    well["Well input"] --> tanks
    tanks --> pump
    ac --> fans["Fans and internal gains"]
    fans --> mass
```

This is a physical balance diagram. Verify actual plumbing routing separately. A weather error can affect both heat and electricity. A shade action changes heat admission without changing the sky. Pumping affects water availability and electrical reserve.

| Project | Source of record | Relationship |
|---|---|---|
| [Earthship](README.md) | Physical inventory, assumptions and dated studies | [Versioned inputs](data/physical.json) for review |
| [Earthship UI](https://github.com/santyr/earthship-ui) | Issued forecasts, measurements in context, comparisons and views | [Master goal](https://github.com/santyr/earthship-ui/blob/main/docs/plans/earthship-solar/Earthship-Solar-Thermal-PV-and-Shades-Master-Goal.md) defines shared WeatherNext computation and future shade simulation |
| [Solar_PV](https://github.com/santyr/Solar_PV) | Electrical equipment and meter semantics | [Forecast boundaries](https://github.com/santyr/Solar_PV/blob/main/docs/operations/pv-forecasting.md) distinguish available and accepted energy |
| [LEX](https://github.com/santyr/lex) | Long-term stewardship and coordination | [Tracker](https://github.com/santyr/lex/blob/main/TRACKER.md) records dependencies |
| [Lexmem](https://github.com/santyr/lexmem) | Proposed durable memory and evidence review | [First bounded source](https://github.com/santyr/lexmem/issues/6) could compare an issued forecast with outcomes after approval |
| [Lightning Goats](https://github.com/lightning-goats/lightning-goats) and [Vision](https://github.com/lightning-goats/lightning-goats-vision) | Animal project, feeder accounting and recognition | Independent operations, subject to animal care priorities |

## Change protocol

Confirm physical changes against primary evidence. Correct the owning record first, then update summaries and derived studies. A consumer should validate units, effective dates and compatibility, pin the reviewed revision and retain the previous version for replay. Never load mutable GitHub content directly into running controls. No automated synchronization or memory transfer is enabled here.

For a future LEX episode, retain what was known, the alternatives, what was chosen, measured consequences and competing explanations. Require explicit release of any private source, correction and withdrawal support. A conclusion from memory cannot change equipment policy.
