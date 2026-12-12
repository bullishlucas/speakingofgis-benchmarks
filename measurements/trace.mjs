
import { PMTiles } from "pmtiles"

const url = process.argv[2]
const realFetch = globalThis.fetch
globalThis.fetch = async (input, init) => {
  const t0 = performance.now()
  const res = await realFetch(input, init)
  const body = await res.arrayBuffer()
  console.log(init.headers.get("range"), res.status, body.byteLength, "B", Math.round(performance.now() - t0), "ms")
  return new Response(body, { status: res.status, headers: res.headers })
}

const archive = new PMTiles(url)
const h = await archive.getHeader()
console.log({ minZoom: h.minZoom, maxZoom: h.maxZoom, tiles: h.numAddressedTiles })
const tile = await archive.getZxy(14, 3743, 6745)
console.log("decoded tile bytes:", tile?.data.byteLength)
