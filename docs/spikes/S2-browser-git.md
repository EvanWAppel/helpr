# S2: Git push from the browser

**Question:** Can free users clone, commit and push to their own GitHub with git running in the browser?

## Findings (2026-12-18)

- **isomorphic-git** implements clone, commit, branch, merge, push and pull in JavaScript on a pluggable file system (works with OPFS / IndexedDB backends such as LightningFS).
- **GitHub's git endpoints don't allow CORS.** A browser `fetch` to `github.com/<repo>.git/info/refs` is blocked (tested; see S4). So git traffic needs a CORS proxy.
- **GitHub's REST API does allow CORS** (tested), so creating a repo, reading the user's profile and similar calls can go straight from the browser with the user's token.
- **@isomorphic-git/cors-proxy** (MIT) only passes requests that look like git, and supports an `authorization` hook. The public instance at cors.isomorphic-git.org is a free sponsored service with no SLA. Don't depend on it.

## Verdict

1. **Self-host the git proxy.** Run `@isomorphic-git/cors-proxy` as Express middleware, as a tiny Node service next to the API, with:
   - `origin` locked to the Helpr site,
   - an upstream allowlist of `github.com` only,
   - an authorization hook requiring a valid Helpr session (stops it being an open proxy),
   - rate limiting per user.
2. **Auth: a GitHub OAuth App** (not a GitHub App), so a learner can push to any repo they own without installing an app per repo. FastAPI exchanges the OAuth code server-side.
   - Sign-in asks for **no scopes** (public profile only).
   - First push upgrades to **`public_repo`**. Users who want private practice repos opt into **`repo`**, with plain-language copy.
   - The token is stored server-side, encrypted, and handed to the browser only for git operations.
3. **Still to do hands-on (needs Evan):** register a GitHub OAuth App (dev callback `http://localhost:5173/auth/callback`). Then run the push test against a scratch repo as part of V2/G2.
