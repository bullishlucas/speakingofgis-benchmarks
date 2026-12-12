
import json, math
import geopandas as gpd
from shapely.geometry import shape, Point

lon, lat = -97.7431, 30.2672
features = json.load(open("iso.json"))["features"]
iso = gpd.GeoSeries([shape(f["geometry"]) for f in features], crs=4326).to_crs(5070)  # equal-area, metres
origin = gpd.GeoSeries([Point(lon, lat)], crs=4326).to_crs(5070)[0]

for f, geom in zip(features, iso):
    reach = max(origin.distance(Point(c)) for c in geom.exterior.coords)
    print(f"{f['properties']['contour']:>4} min  area {geom.area / 1e6:7.1f} km2  "
          f"reach {reach / 1000:5.2f} km  fills {geom.area / (math.pi * reach ** 2):.1%} of its circle")

ten = iso[[f["properties"]["contour"] for f in features].index(10)]
for mph in (25, 30):
    circle = origin.buffer(mph * 1609.344 / 6, 256)  # metres covered in 10 minutes
    inside = ten.intersection(circle).area
    print(f"{mph} mph circle: {inside / circle.area:.1%} reachable, {1 - inside / ten.area:.1%} of drive area outside")
