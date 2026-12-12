import { Map as MapLibreMap, addProtocol, type GeoJSONSource } from "maplibre-gl"
import { Protocol } from "pmtiles"
import { layers, namedFlavor } from "@protomaps/basemaps"

const protocol = new Protocol()
addProtocol("pmtiles", protocol.tile)

const map = new MapLibreMap({
  container: "map",
  center: [-97.7431, 30.2672],
  zoom: 10,
  style: {
    version: 8,
    glyphs: "https://protomaps.github.io/basemaps-assets/fonts/{fontstack}/{range}.pbf",
    sprite: "https://protomaps.github.io/basemaps-assets/sprites/v4/light",
    sources: {
      protomaps: {
        type: "vector",
        url: "pmtiles://https://maps.example.com/austin.pmtiles",
        attribution: '<a href="https://protomaps.com">Protomaps</a> © <a href="https://openstreetmap.org/copyright">OpenStreetMap</a>',
      },
    },
    layers: layers("protomaps", namedFlavor("light"), { lang: "en" }),
  },
})

type Isochrone = GeoJSON.FeatureCollection<GeoJSON.Polygon | GeoJSON.MultiPolygon, { contour: number }>

async function drawIsochrone(lon: number, lat: number) {
  const res = await fetch("/api/isochrone", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ lon, lat, minutes: [5, 10, 15] }),
  })
  const data: Isochrone = await res.json()
  const source = map.getSource("isochrone") as GeoJSONSource | undefined
  if (source) return source.setData(data)
  map.addSource("isochrone", { type: "geojson", data })
  map.addLayer({
    id: "isochrone-fill",
    type: "fill",
    source: "isochrone",
    paint: {
      "fill-color": ["match", ["get", "contour"], 5, "#b84a27", 10, "#e8a25c", "#0f6b6e"],
      "fill-opacity": 0.45,
    },
  })
}

map.on("click", (e) => drawIsochrone(e.lngLat.lng, e.lngLat.lat))
