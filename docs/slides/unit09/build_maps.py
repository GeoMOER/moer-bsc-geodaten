"""Render the Unit 09 maps from three original Natural Earth ZIP files.

Run with /usr/bin/python3 build_maps.py DIRECTORY_WITH_ZIPS. The source files are
ne_50m_admin_0_countries.zip, ne_10m_populated_places.zip and
ne_10m_rivers_lake_centerlines.zip from naturalearthdata.com.
"""
from pathlib import Path
import sys

import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patheffects as effects
from pyproj import CRS, Transformer
from shapely.geometry import Point, box

ASSETS = Path(__file__).resolve().parent / "assets"
INK, WATER, LAND = "#14324a", "#dceef6", "#f7f3e8"
AFRICA, GREENLAND = "#da9951", "#246c85"


def read_zip(folder, name):
    return gpd.read_file("zip://" + str((folder / f"ne_{name}.zip").resolve()))


def label(ax, x, y, text, size, offset=(0, 0), **kwargs):
    return ax.annotate(text, (x, y), xytext=offset, textcoords="offset points",
                       fontsize=size, color=INK, ha="center", va="center",
                       path_effects=[effects.withStroke(linewidth=2.8, foreground="white")],
                       **kwargs)


def regional_map(countries, rivers, cities, point, city_names, map_labels, name):
    lon, lat = point
    crs = CRS.from_proj4(f"+proj=aeqd +lat_0={lat} +lon_0={lon} +datum=WGS84 +units=m")
    tr = Transformer.from_crs(4326, crs, always_xy=True)
    clip = box(lon - 12, lat - 7, lon + 12, lat + 7)
    fig, ax = plt.subplots(figsize=(7.1, 4.65))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_facecolor(WATER)
    countries.clip(clip).to_crs(crs).plot(ax=ax, facecolor=LAND, edgecolor="#837f6f", linewidth=.8)
    rivers.clip(clip).to_crs(crs).plot(ax=ax, color="#8bbcc9", linewidth=.6)
    for city, (display, offset) in city_names.items():
        feature = cities[(cities.NAME == city) & cities.intersects(clip)].geometry.iloc[0]
        x, y = tr.transform(feature.x, feature.y)
        ax.plot(x, y, "o", ms=3.5, color=INK)
        label(ax, x, y, display, 11.5, offset)
    for text, xpos, ypos in map_labels:
        label(ax, *tr.transform(xpos, ypos), text, 11, fontstyle="italic")
    ax.scatter([0], [0], marker="o", s=180, color="#a32123", edgecolor="white", linewidth=1.6, zorder=5)
    label(ax, 0, 0, name, 13, (0, 16), weight="bold", zorder=6)
    ax.set_xlim(-480000,480000)
    ax.set_ylim(-314366,314366)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.plot([-430000,-330000], [-268000,-268000], lw=2, color=INK)
    label(ax, -380000,-268000, "100 km", 9, (0, 8))
    for spine in ax.spines.values():
        spine.set_color("#9caeb7")
    fig.savefig(ASSETS / ("koordinaten-" + ("a" if name.startswith("A") else "b") + ".png"), dpi=160)
    plt.close(fig)


def comparison(countries):
    # Both maps show the same Atlantic sector, including the complete Greenland
    # outline and mainland Africa. Estimate ratios within each map, not across maps.
    sector = box(-79,-38,58,84)
    features = countries.clip(sector, keep_geom_type=True)
    africa = features.CONTINENT == "Africa"
    greenland = features.ADM0_A3 == "GRL"
    fig, axes = plt.subplots(1,2,figsize=(8,5.25))
    fig.subplots_adjust(left=.01, right=.99, top=.93, bottom=.015, wspace=.06)
    for ax, crs, title in zip(axes, [3395,8857], ["A  ·  World Mercator","B  ·  Equal Earth"]):
        layer = features.to_crs(crs)
        ax.set_facecolor(WATER)
        layer.plot(ax=ax, facecolor=LAND, edgecolor="#a4a39c", linewidth=.28)
        layer[africa].plot(ax=ax, color=AFRICA, edgecolor=AFRICA, linewidth=.2)
        layer[greenland].plot(ax=ax, color=GREENLAND, edgecolor=GREENLAND, linewidth=.4)
        ax.set_aspect("equal")
        ax.autoscale(tight=True)
        ax.margins(.035)
        ax.set_xticks([])
        ax.set_yticks([])
        for spine in ax.spines.values():
            spine.set_color("#afc3cf")
        ax.set_title(title, fontsize=15, color=INK, weight="bold")
    fig.savefig(ASSETS / "afrika-groenland-projektionen.png", dpi=180)
    plt.close(fig)
    full = countries.to_crs(8857)
    return full[full.CONTINENT == "Africa"].area.sum() / full[full.ADM0_A3 == "GRL"].area.sum()


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    countries = read_zip(folder, "50m_admin_0_countries")
    rivers = read_zip(folder, "10m_rivers_lake_centerlines")
    cities = read_zip(folder, "10m_populated_places")
    station = (8.772181, 50.814287)
    swapped = station[::-1]
    assert countries[countries.contains(Point(*station))].ADM0_A3.tolist() == ["DEU"]
    assert not countries.contains(Point(*swapped)).any()
    regional_map(countries, rivers, cities, station,
                 {"Frankfurt":("Frankfurt am Main",(26,-10)),"Kassel":("Kassel",(16,8)),
                  "Cologne":("Köln",(-8,-9)),"Hanover":("Hannover",(5,10)),
                  "Leipzig":("Leipzig",(0,-10))},
                 [("Deutschland",11.2,48.95)], "A · Firmaneiplatz")
    regional_map(countries, rivers, cities, swapped,
                 {"Eyl":("Eyl",(-9,-7)),"Boosaaso":("Boosaaso",(0,10)),
                  "Garoowe":("Garoowe",(-5,12))},
                 [("Somalia",47.6,7.8),("Indischer Ozean",52.9,7.5)], "B")
    print(f"Area ratio Africa / Greenland in Equal Earth: {comparison(countries):.3f}")
