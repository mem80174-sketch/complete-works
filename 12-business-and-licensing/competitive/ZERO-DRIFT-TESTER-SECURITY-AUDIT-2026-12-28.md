# Zero-Drift Tester Black-Box Security Audit

Private. Prepared for the project. Monday Dec 28, 2026, evening PT.
Read-only audit. No code changed, nothing deployed, no PRs opened.

Target: https://zero-drift-compute.apps.project-tooling.bot (API: POST /api/evaluate)
Source: project-tooling repo [REDACTED]/zero-drift-compute (visibility: private)

## Verdict

The black box holds. No engine code, internals, source maps, secrets, stack traces, internal paths, or timing telemetry reached the browser, and every error came back as a short generic message. The conserved computation runs only on the server.

There are no High findings. The real issues are abuse controls that do not work as written on the live host (rate limit and body-size limit), missing hardening headers, and one trade-secret hygiene point: the private repo's leak-check script lists internal project codenames.

About 100 requests were sent in total, including one burst of 24. No flood.

## What was checked

- Homepage HTML, all 8 JS/CSS chunks it loads, the RSC payload (/index.rsc), and /og.jpg.
- Paths: /robots.txt, /sitemap.xml, /.git/HEAD, /.git/config, /.git/, /.env, /.env.local, /.env/, /api, /api/debug, /api/health, /admin, /debug, /_next, /server.js, /package.json, /.next/BUILD_ID, two .js.map files, /scripts/check-leaks.mjs, /lib/server/conserved.ts, /index.txt, /.well-known/security.txt.
- API: normal runs, chain depth 64, empty object, empty vector, NaN/Infinity strings and literals, wrong types, array body, very large and very small numbers, 3,000-level nested JSON, bad JSON, wrong or missing content-type, prototype keys, 512 and 513 element vectors, 70 KB and 300 KB bodies (normal and chunked), GET, HEAD, PUT, DELETE, OPTIONS, cross-origin POST, spoofed x-forwarded-for / x-real-ip, and a burst of 24.
- Repo: branch cursor/live-blackbox-teaser-5946 (the code lives there; main only has the placeholder README). Read all server, client, and script files, package.json, lockfile versions, and commit history.

## Findings

### High

None.

### Medium

**M1. Rate limit does not hold on the live host.**
Evidence: source sets 30 requests per minute per IP (lib/server/rate-limit.ts) and keeps counters in process memory. Live, the x-ratelimit-remaining header jumped up and down between requests (for example 25, 24, 23, 21, 20, 26, 19 in one burst), which means requests are spread across several server instances that do not share counters. More than 30 requests went out from this one IP inside a minute, and no 429 ever came back. The code also trusts the first x-forwarded-for (or x-real-ip) value as the client IP; the spoof test was inconclusive because the counters were already inconsistent. Impact: someone can script many more evaluations than intended. This costs compute but does not expose the method, since each answer is only final results.
Fix: enforce the limit at the hosting edge or in a shared store, and key it on the platform-set client IP rather than a header the caller can send.

**M2. The 64 KB request body limit is not enforced live.**
Evidence: source rejects bodies over 65,536 bytes, but only by reading the content-length header. Live, a 70,073-byte body and a roughly 300 KB body both returned 200, with a normal content-length and with chunked transfer. The 512-number vector cap does work (513 numbers returned 400). Impact: larger request bodies are accepted and parsed than intended. Low practical risk because of platform limits, but the guard is not doing its job.
Fix: count bytes while reading the body stream and stop at 64 KB, instead of trusting content-length.

**M3. The private repo's leak-check script lists internal codenames.**
Evidence: scripts/check-leaks.mjs contains a denylist of internal terms (including HoldGate, Collatz, Syldrun, mantissa, Sotelo, and others). The repo is private, the script is not served (404), and none of those terms appear in any live asset. But if the repo were ever made public or leaked, that list itself would reveal names of private projects and ideas.
Fix: keep the repo private, and move the denylist to a separate private file outside the deployed repo (or store only hashes of the terms), so the repo holds no list of secret names.

### Low

**L1. Hardening headers are partly missing.**
Evidence: present - Strict-Transport-Security (max-age=63072000; includeSubDomains; preload), X-Frame-Options SAMEORIGIN, Content-Security-Policy frame-ancestors 'self', X-Robots-Tag noindex. No Server or X-Powered-By header (good). Missing - X-Content-Type-Options: nosniff, Referrer-Policy, Permissions-Policy, and a full CSP (script-src, default-src). The page loads Google Fonts from fonts.googleapis.com and fonts.gstatic.com.
Fix: add nosniff, Referrer-Policy: no-referrer (or strict-origin-when-cross-origin), Permissions-Policy, and a CSP that allows only self plus the Google Fonts hosts.

**L2. access-control-allow-origin: * on the HTML page, 404 page, and static assets.**
Evidence: homepage and chunk responses carry it. The API responses did not carry it, and the OPTIONS preflight returned no CORS allow headers, so other sites' scripts cannot read API results through a browser. Impact: minimal, since the page is public.
Fix: remove the wildcard on static responses if the host allows it.

**L3. Extreme inputs cause a generic 500 or misleading results.**
Evidence: {"vector":[1e308,-1e308,1e-320,5e-324,1.7976...e308]} and three copies of the largest double with chain depth 64 returned HTTP 500 {"ok":false,"error":"Evaluation failed."} with no stack or path. {"vector":[1e38,3e38],"baseline":"bf16"} also returned 500, likely because the BF16 running sum overflows to infinity. A single 1e308 in FP8 returned baseline elements [0] and sum 0, although FP8 E4M3 normally saturates at 448 (1000 correctly became 448). Very small inputs such as [5e-324, 1e-310] returned the exact sum as "0." because the decimal output stops at 48 places, and that "0." is written into the receipt. Impact: no leak, but a careful tester could see odd results and doubt the demo.
Fix: cap input magnitude (for example absolute value up to 1e15), return a 400 for out-of-range values, make FP8 saturation explicit, and print tiny exact sums in exponent form instead of "0.".

**L4. Content-type is not checked.**
Evidence: POST with content-type text/plain, or with no content-type, was accepted and evaluated. No cookies or login exist, so this is not a CSRF risk.
Fix: require application/json and return 415 otherwise.

**L5. Output shows the conserved result equals the exact sum.**
Evidence: every successful response includes reference.exactSum, and conservedResult.exactSum always matched it, with drift 0. conservedResult.elements is the input vector unchanged, and baselineResult.elements are the standard quantized inputs. No per-step trace, intermediate state, or timing is returned. In the repo, lib/server/conserved.ts computes the exact sum with arbitrary-precision rational arithmetic and checks it against itself. So the teaser shows the result of conservation, not a proprietary mechanism, and the repo holds no higher-tier method. A visitor can infer that the entry-tier output equals exact arithmetic, which the page already presents as the point of the demo, but not how a hardware tier would achieve it.
Fix: none required for secrecy. Optionally drop the duplicate elements arrays to keep responses smaller.

**L6. Code lives on a side branch.**
Evidence: main contains only a placeholder README; the app is commit 508f8ef on branch cursor/live-blackbox-teaser-5946. No pull requests exist. Not a security hole, but easy to lose track of.
Fix: merge that branch into main so the default branch holds the deployed source.

## Checks that passed

- No sourceMappingURL, sourcesContent, or .map files (both .map probes returned 404).
- No engine markers in client files: quantizeFp8E4M3, quantizeBf16, quantizeInt8Tensor, runConservedEngine, float64ToRational, exactChainSum, runBaseline, E4M3_FINITE, requantizeInt8Running, lib/server, server-only all absent. The client chunk only parses input, builds presets, and calls fetch("/api/evaluate").
- No internal codenames, API keys, env vars, or secrets in live assets or the repo. No process.env use in client code.
- All debug and hidden paths returned 404 (/.git/ redirects to /.git, which is 404). GET /api/evaluate returns 405 "Use POST /api/evaluate."; PUT, DELETE, and HEAD return 405.
- Malformed input returns short 400 messages only. Deeply nested JSON (3,000 levels) was rejected cleanly. Prototype keys were ignored.
- Vector length capped at 512 on client and server. NaN and Infinity rejected.
- Server modules import "server-only"; productionBrowserSourceMaps is false; poweredByHeader is false.
- Dependencies: next 16.5.3 (after the Dec 15, 2026 security release fixed in 16.5.2), react and react-dom 19.2.9, server-only 0.0.1, sharp 0.35.6, postcss 8.5.23. No known issue found for next 16.5.3.
- Repo visibility: private.
- Response times: about 0.3 to 0.5 s normally, about 1.1 s for 512 values at chain depth 64, about 2.1 s for the largest allowed payload.
