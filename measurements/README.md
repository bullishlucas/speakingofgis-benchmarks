# Measurements behind the guides (24 Nov 2026)

Raw inputs and the exact scripts that produced the numbers published in the guides. Not part of the app build.

| File | Produces | Guide |
|---|---|---|
| `bench.txt` | curl timing rows, 5 requests per URL (`name i code dns connect tls ttfb total size cache`) | benchmarking, /benchmarks |
| `bench.mjs` | the published Node benchmark script | benchmarking |
| `compare.py` | isochrone vs circle areas from Valhalla `iso.json` (GeoPandas 1.2.0, Shapely 2.2.0) | isochrones vs circles |
| `balance.py` | the published territory algorithm; input: TIGERweb `zcta.geojson` (query in the guide) | ZCTA territories |
| `trace.mjs`, `pm2.mjs` | PMTiles range-request traces against build.protomaps.com/20261120.pmtiles | PMTiles on R2 |
| `map.ts`, `iso-proxy.ts` | typechecked with `tsc --strict` against maplibre-gl 6.19.0, pmtiles 4.5.0, @protomaps/basemaps 5.7.2, @types/geojson | drive-time maps |

`src/data/isochrones-austin.json` and `src/data/zcta-territories.json` are SVG-projected copies of the Valhalla response and the
balanced ZCTA assignment (EPSG:5070, simplified) used by the figures.

The Austin basemap adds generalized roads, parks and water from the [2025 Census TIGER/Line files](https://www2.census.gov/geo/tiger/TIGER2025/).
Run `uv run research/measurements/austin_context.py` from the project root to regenerate `public/data/austin-context.svg`.
These layers use the same projection, scale and downtown origin as the Valhalla paths. They are for map context only and do not enter the measurements.
