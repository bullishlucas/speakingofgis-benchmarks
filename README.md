# Speaking of GIS — Reproducible Benchmarks & Code

Reproducible scripts, raw timing outputs, and open datasets behind the developer guides published at [speakingofgis.com](https://speakingofgis.com).

## Contents

| Path | Description | Guide |
| --- | --- | --- |
| `measurements/map.ts`, `measurements/iso-proxy.ts` | Strict TypeScript MapLibre GL JS 6 + PMTiles 4 + Valhalla proxy | [Drive-Time Maps Without the Google Maps API](https://speakingofgis.com/guides/drive-time-maps-without-google-maps-api) |
| `measurements/compare.py` | Equal-area (EPSG:5070) comparison of Valhalla Austin isochrones vs 25/30 mph radius circles | [Valhalla Isochrones vs. Radius Circles](https://speakingofgis.com/guides/valhalla-isochrones-vs-radius-circles) |
| `measurements/balance.py` | Contiguous sales-territory balancing with GeoPandas, libpysal, and NetworkX on 57 Austin ZCTAs | [Balancing Sales Territories with US Census ZCTAs](https://speakingofgis.com/guides/balancing-sales-territories-census-zctas) |
| `measurements/trace.mjs`, `measurements/pm2.mjs` | HTTP range-request tracer for Protomaps planet PMTiles builds | [Self-Hosting Vector Tiles with PMTiles on Cloudflare R2](https://speakingofgis.com/guides/self-hosting-vector-tiles-pmtiles-cloudflare-r2) |
| `measurements/bench.mjs`, `measurements/bench.txt` | Reproducible Node 24 & curl TTFB / TLS / cache-header benchmark for public OSM endpoints | [Benchmarking OpenStreetMap Endpoints](https://speakingofgis.com/guides/benchmarking-openstreetmap-endpoints) |
| `data/austin-zcta-territories.{csv,json}` | Balanced 4-territory assignment across 57 Austin 2020 Census ZCTAs (CC BY 4.0) | [Balancing Sales Territories with US Census ZCTAs](https://speakingofgis.com/guides/balancing-sales-territories-census-zctas) |

## Attribution & Licenses

- Code in `measurements/`: MIT License.
- `data/austin-zcta-territories.{csv,json}`: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (derived from US Census Bureau 2020 TIGERweb public-domain ZCTA boundaries and POP100 counts).
- OpenStreetMap routing/tile examples: © OpenStreetMap contributors (ODbL).
