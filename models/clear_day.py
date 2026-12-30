"""Offline seasonal sensitivity at a representative latitude. Prints CSV."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import pvlib as pv

d = json.loads((Path(__file__).resolve().parents[1] / "data/physical.json").read_text())
g, a = d["glazing"], d["assumptions"]
area = g["width_in"] * g["slope_height_in"] * 0.0254**2 * g["count"]
assert sum(g["planned_zones"].values()) == g["count"]
assert abs(area - 47.23603456) < 1e-7
# Synthetic meridian and latitude. Longitude sets the clock only.
site = pv.location.Location(38.5, 0, tz="UTC", altitude=a["altitude_m"])
plane = g["tilt_from_horizontal_deg"], g["azimuth_true_deg"]


def evaluate(date):
    times = pd.date_range(date, periods=1440, freq="min", tz="UTC")
    sun = site.get_solarposition(times)
    sky = site.get_clearsky(times, model="ineichen", solar_position=sun,
                            linke_turbidity=a["linke"])
    angles = sun.apparent_zenith, sun.azimuth
    poa = pv.irradiance.get_total_irradiance(
        *plane, *angles, sky.dni, sky.ghi, sky.dhi,
        dni_extra=pv.irradiance.get_extra_radiation(times),
        albedo=a["albedo"], model="haydavies")
    incidence = pv.irradiance.aoi(*plane, *angles)
    iam = pv.iam.ashrae(incidence, b=a["iam_b"])
    power = area * (poa.poa_direct * iam * a["normal_shgc"]
                    + poa.poa_diffuse * a["diffuse_shgc"]) / 1000
    incoming = area * poa.poa_global / 1000
    assert np.isfinite(power).all() and np.isfinite(incoming).all()
    assert ((power >= 0) & (power <= incoming + 1e-8)).all()
    return incoming.sum()/60, power.sum()/60, power.max()


if __name__ == "__main__":
    print("date,incident_kWh,open_gain_kWh_thermal,peak_kW_thermal")
    for day in ("2026-03-20", "2026-06-21", "2026-09-22", "2026-12-21"):
        print(day, *(f"{x:.2f}" for x in evaluate(day)), sep=",")
