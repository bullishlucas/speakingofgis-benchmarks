import { PMTiles } from "pmtiles"
const url = process.argv[2]; let log = []
const rf = globalThis.fetch
globalThis.fetch = async (u, init) => { const t0 = performance.now(); const r = await rf(u, init); const b = await r.arrayBuffer(); log.push(`${init.headers.get("range")} -> ${r.status} ${b.byteLength}B ${Math.round(performance.now()-t0)}ms`); return new Response(b, { status: r.status, headers: r.headers }) }
const p = new PMTiles(url)
const step = async (name, fn) => { log = []; const v = await fn(); console.log(name, v ?? "", "\n  " + log.join("\n  ")) }
const h = await p.getHeader()
await step("header", async () => "(cached)")
console.log(h.rootDirectoryOffset, h.rootDirectoryLength, h.jsonMetadataOffset, h.jsonMetadataLength, h.leafDirectoryOffset, h.leafDirectoryLength, h.tileDataOffset, h.tileDataLength, h.numTileContents)
await step("metadata", async () => { await p.getMetadata(); })
const t2=(z,lon,lat)=>{const n=2**z,r=lat*Math.PI/180;return [z,Math.floor((lon+180)/360*n),Math.floor((1-Math.log(Math.tan(r)+1/Math.cos(r))/Math.PI)/2*n)]}
for (const [z,x,y] of [[0,0,0],t2(10,-97.7431,30.2672),t2(14,-97.7431,30.2672),t2(14,-97.7331,30.2672)]) await step(`tile ${z}/${x}/${y}`, async () => (await p.getZxy(z,x,y))?.data.byteLength + "B decompressed")
