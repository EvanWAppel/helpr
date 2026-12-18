# S4: Bring-your-own-key from the browser

**Question:** Which AI providers can the browser call directly with the user's key, and which need the Helpr relay?

**Method (2026-12-18):** `fetch` from a third-party origin (pyodide.org) in Chromium with deliberately invalid keys. If a 4xx comes back, CORS allowed it. "Failed to fetch" means CORS blocked it.

| Endpoint | Result |
|---|---|
| Anthropic `POST /v1/messages` with `anthropic-dangerous-direct-browser-access: true` | ✅ Reachable (401 for the bad key) |
| Anthropic without that header | ❌ Blocked |
| OpenAI `POST /v1/chat/completions` | ❌ Blocked |
| Google Gemini `GET /v1beta/models?key=…` | ✅ Reachable (400 for the bad key) |
| GitHub REST API (`api.github.com`) | ✅ Reachable (200) |
| GitHub git smart-HTTP (`github.com/<repo>.git/info/refs`) | ❌ Blocked (affects S2) |

## Verdict

- **Anthropic and Google: direct from the browser.** Always send Anthropic's browser-access header. The key never touches Helpr servers.
- **OpenAI: through the stateless relay** (`api/`), as an endpoint that forwards the request with the user's key in a header. It doesn't log bodies or headers and keeps nothing; a test asserts that (TASKS A2).
- Keep the relay generic (an allowlist of provider hosts), so a provider can move between "direct" and "relay" by config if its CORS policy changes.
- UI copy: explain that keys stay in the browser (localStorage, scoped to the Helpr origin), and offer a "forget key" button.
