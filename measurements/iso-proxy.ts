const VALHALLA = process.env.VALHALLA_URL ?? "http://localhost:8002"

export async function isochrone(lon: number, lat: number, minutes: number[]) {
  if (minutes.length > 4 || minutes.some((m) => !(m > 0 && m <= 120))) throw new Error("1-4 contours, each 1-120 minutes")
  const res = await fetch(`${VALHALLA}/isochrone`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      locations: [{ lat, lon }],
      costing: "auto",
      contours: minutes.map((time) => ({ time })),
      polygons: true,
      denoise: 0.5,
      generalize: 50,
    }),
    signal: AbortSignal.timeout(10_000),
  })
  if (!res.ok) throw new Error(`Valhalla ${res.status}: ${await res.text()}`)
  return res.json()
}
