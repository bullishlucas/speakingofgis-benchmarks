
const UA = "your-benchmark/1.0 (+https://example.com/contact)"
const urls = process.argv.slice(2)
const runs = 20
const pauseMs = 3000 // stay well under every public policy

const pct = (xs, p) => xs.toSorted((a, b) => a - b)[Math.max(0, Math.ceil((p / 100) * xs.length) - 1)]

for (const url of urls) {
  const ok = []
  let errors = 0
  const cache = new Map()
  for (let i = 0; i < runs; i++) {
    const t0 = performance.now()
    try {
      const res = await fetch(url, { headers: { "User-Agent": UA }, signal: AbortSignal.timeout(15_000) })
      const ttfb = performance.now() - t0
      await res.arrayBuffer()
      const hit = res.headers.get("x-cache") ?? res.headers.get("cf-cache-status") ?? "none"
      cache.set(hit, (cache.get(hit) ?? 0) + 1)
      if (res.ok) ok.push(ttfb)
      else errors++
    } catch {
      errors++
    }
    await new Promise((r) => setTimeout(r, pauseMs))
  }
  console.log(url)
  console.log(`  p50 ${Math.round(pct(ok, 50))} ms  p95 ${Math.round(pct(ok, 95))} ms  errors ${errors}/${runs}  cache ${JSON.stringify(Object.fromEntries(cache))}`)
}
