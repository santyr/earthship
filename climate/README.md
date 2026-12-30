# Sun, weather and air exchange

Use Denver local days for household comparisons and UTC intervals for energy accounting. The site has a mapped mountain skyline. The [terrain model](https://github.com/santyr/earthship-ui/blob/main/openhab/household-solar-horizon.json) samples the horizon every 7.5° from true north. Inspect actual first and last direct sun separately for glass and panels. Nearby shadows can differ from mapped terrain.

The [seasonal comparison](../energy/passive-solar.md#seasonal-comparison) holds air clarity constant. Real winters include cloud episodes, recovery days, snow on the array and changing reflection from the ground. Build monthly distributions from qualified observations with sample counts and gaps before publishing typical yields.

Ventilation changes both indoor temperature and electrical demand. Preserve actual window, skylight and fan states where verified. A cool night with open vents is a poor calibration case for closed-envelope heat loss. Record wind, rain, indoor and outdoor temperature, smoke constraints and manual changes where available. Keep uncertain opening states explicit.
