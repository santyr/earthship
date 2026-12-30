# Maintaining the Earthship reference

Start with [the system map](ARCHITECTURE.md) and [history](HISTORY.md). This is public documentation. Keep coordinates, network topology, private schedules, identifiers, raw telemetry, original deeds and unredacted construction records outside Git.

Classify facts as owner-reported, measured, manufacturer-rated, assumed, calculated or calibrated. Include date, source, scope, units and uncertainty. Use null for unknowns. Preserve superseded values in history. Distinguish proposed, installed, verified and operating equipment.

Review [physical inputs](data/physical.json) before editing calculations. On changes bump the revision, run `python models/clear_day.py`, compare with the saved CSV and explain any differences. Check relative links. The area assertion deliberately guards the current aperture baseline. Update it only when independent measurements justify a new baseline.

Keep the offline study separate from the operational WeatherNext model. Respect each linked repository's ownership. No command, device setting, deployment, private export or model promotion follows from updating these records.
