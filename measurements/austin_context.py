"""Generalize public TIGER/Line data to the existing Austin isochrone coordinates.

From the repo root, run with uv run research/measurements/austin_context.py.
Pass a directory containing the three original ZIPs to work offline.
"""
# /// script
# requires-python = ">=3.11"
# dependencies = ["pyproj==3.7.2", "pyshp==3.1.14", "shapely==2.2.0"]
# ///
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve
from xml.etree import ElementTree as ET

from pyproj import Transformer
import shapefile
from shapely.geometry import box, shape
from shapely import transform

ROOT = Path(__file__).resolve().parents[2]
iso = json.loads((ROOT / "src/data/isochrones-austin.json").read_text())
project = Transformer.from_crs(4326, 5070, always_xy=True).transform
x0, y0 = project(-97.7431, 30.2672)
scale = iso["kmPx"] / 1000
ox, oy = iso["origin"]
frame = box(-160, -1, 790, iso["h"] + 1)


def screen(x, y):
    x, y = project(x, y)
    return ox + (x - x0) * scale, oy - (y - y0) * scale


def features(layer, county="48453"):
    name = f"tl_2025_{county}_{layer}.zip"
    with TemporaryDirectory() as tmp:
        path = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tmp)) / name
        if not path.exists():
            urlretrieve(f"https://www2.census.gov/geo/tiger/TIGER2025/{layer.upper()}/{name}", path)
        with shapefile.Reader(path) as reader:
            for record in reader.iterShapeRecords(bbox=(-98.04, 30.04, -97.45, 30.50)):
                yield record.record.MTFCC, transform(shape(record.shape.__geo_interface__), screen, interleaved=False).intersection(frame)


def paths(geom):
    if geom.is_empty:
        return
    if hasattr(geom, "geoms"):
        for part in geom.geoms:
            yield from paths(part)
    elif geom.geom_type == "Polygon":
        if geom.area >= 5:
            yield from paths(geom.exterior)
            for hole in geom.interiors:
                yield from paths(hole)
    elif geom.length >= 3:
        points = geom.simplify(1.2).coords
        yield "M" + " ".join(f"{round(x)},{round(y)}" for x, y in points)


layers = {k: [] for k in ("parks", "water", "streets", "roads", "highways")}
for kind, road in features("roads"):
    if kind == "S1400" and road.length >= 54:
        layers["streets"].extend(paths(road))
    elif kind in ("S1100", "S1200"):
        layers["highways" if kind == "S1100" else "roads"].extend(paths(road))
for kind, area in features("arealm", "48"):
    if kind in ("K2180", "K2181", "K2182", "K2186", "K2187", "K2188", "K2189"):
        layers["parks"].extend(paths(area))
for _, area in features("areawater"):
    layers["water"].extend(paths(area))

# Export geometry definitions only. The figures choose the viewport and styling.
svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg")
defs = ET.SubElement(svg, "defs")
for name, parts in layers.items():
    ET.SubElement(defs, "path", id=name, d="".join(dict.fromkeys(parts)))
ET.indent(svg)
output = ROOT / "public/data/austin-context.svg"
output.parent.mkdir(exist_ok=True)
output.write_text(ET.tostring(svg, encoding="unicode") + "\n")
