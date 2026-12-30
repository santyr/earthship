# How much heat can the front windows collect?

**First assessment · 30 December 2026** · [Building reference](../building/README.md) · [Thermal storage](thermal-storage.md) · [Study data](../experiments/clear-days.csv)

On a clear winter solstice, the best available site calculation gives **about 241 kWh of solar heat gain** through the entire unshaded front wall over the day. Peak gain is about **39.5 kW around 11:19 MST**. This describes heat entering the building. The fraction that can keep the household comfortable overnight remains unknown.

## Why winter collection is so strong

A plane tilted 64.5° up from horizontal has an outward normal 25.5° above the horizon. At a representative latitude of 38.5° N, the winter midday sun is about 28° high. The front faces 15° east of south, favoring morning collection. Summer noon sunlight strikes at a much shallower angle to the glass, but a long summer day still admits substantial heat.

Each insulated unit contributes one aperture. The 88-inch dimension runs along the glass. Using 26 × 32 × 88 square inches gives 508.44 ft² or 47.236 m². The projection onto the solar beam enters the radiation calculation only once. Verify that the reported dimensions exclude frames and dividers.

## Site calculation and independent check

The [original engineering calculation](https://github.com/santyr/earthship-ui/blob/ef1471a6cb6aed532a82f8d4e353f4073bb0d5fc/docs/plans/earthship-solar/physical-models.md#reference-checks) used one-minute sun positions, an Ineichen clear sky, Hay–Davies diffuse light, ground reflectance 0.20, assumed altitude 1,950 m and Linke turbidity 2.309. The reference glass has solar heat gain coefficient 0.760 head-on and 0.659 for diffuse light. Both are assumptions pending a product identification.

| December 21, 2026 scenario | Gross heat through glass |
|---|---:|
| Original site, open horizon | ≈245 kWh |
| Same site with the mapped skyline | ≈241 kWh |
| Independent representative latitude, unobstructed | 246.22 kWh |

The mapped terrain removes roughly 4 kWh in this example. It blocks direct sun and the beam contribution to ground reflection. Diffuse sky was held fixed. Nearby structures, vegetation, dirty glass, snow, actual cloud and shade positions can have different effects. Agreement between two calculations sharing assumptions gives no field validation.

### Seasonal comparison

The [offline calculation](../models/clear_day.py) holds atmospheric clarity constant to isolate seasonal geometry. It uses a synthetic meridian, no terrain and a simplified angle response. The following are individual modeled days. Do not multiply them into annual yields.

| Day in 2026 | Incident on glass, kWh | Heat gain, kWh thermal | Peak gain, kW |
|---|---:|---:|---:|
| Mar 20 | 370.64 | 264.19 | 38.85 |
| Jun 21 | 270.02 | 180.33 | 28.12 |
| Sep 22 | 364.52 | 259.69 | 38.17 |
| Dec 21 | 334.31 | 246.22 | 39.49 |

For each minute multiply the incident beam by the normal coefficient and its incidence modifier. Multiply sky and ground components by the diffuse coefficient. Sum, multiply by area, then divide watt-minutes by 60,000 for kWh. SHGC already includes the portion of absorbed energy released inward. A second transmission factor would count the loss twice.

At 1,000 W/m² of perpendicular beam alone the reference calculation gives 35.90 kW. The modeled peak includes diffuse and reflected light too. A 10% reduction in clear aperture alone changes the 241 kWh case to about 217 kWh. A simultaneous 10% relative reduction in both gain coefficients brings it to 195 kWh. These are sensitivity examples, not confidence limits.

### Reproduce the comparison

From the repository root with Python and the [tested dependencies](../models/requirements.txt), run

```sh
python models/clear_day.py
```

Compare with [the saved CSV](../experiments/clear-days.csv). The script uses pvlib's ASHRAE incidence modifier with b = 0.10, and applies the diffuse coefficient to the entire sky term including circumsolar light. The original site study used an angle-dependent glass curve. Keep precise site geometry in HOME's private configuration. Use the shared WeatherNext resource for forecasts. This offline calculation has no live inputs.

Next measure how much of this heat remains at sunset and at dawn using the [field protocol](../experiments/thermal-response.md).
