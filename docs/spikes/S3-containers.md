# S3: Container host for the paid tier

**Question:** Where do paid users' real Linux containers run, within about $0.50/user/month for ~30 active hours?

## Prices (list, 2026-12-18)

| Option | Running cost (~1 vCPU / 1 GB) | When idle | Fit |
|---|---|---|---|
| **Fly.io Sprites** | ~$0.06/hr (CPU $0.0385/CPU-hr + RAM $0.022/GB-hr, billed on use) | Compute free while asleep; cold storage $0.02/GB-mo | Built for per-user persistent sandboxes that sleep and wake |
| **Fly.io Machines** + volume | ~$0.006–0.012/hr (shared CPU) | Stopped machine: rootfs $0.15/GB-mo; volume $0.15/GB-mo | Cheapest compute; we manage start/stop and volumes ourselves |
| E2B | ~$0.067/hr (reserved) | Billed while running; Hobby gets $100 one-time credit | Good SDK; per-session sandboxes, persistence costs extra work |
| Daytona | ~$0.067/hr (reserved) | $200 starter credit | Similar to E2B |

30 hours/month on Sprites is about $1.80 at full CPU. Typical learner usage is mostly idle-in-terminal, so actual CPU use is far lower, and billing is on use. On Machines it's about $0.20–0.40 plus about $0.15–0.30 of storage.

## Verdict (provisional)

- **Primary: Fly.io Machines with one volume per user.** It's the cheapest and stays well inside the $0.50 budget. Machines auto-stop on idle and auto-start on connect. It's the same provider as the API (S5), so one bill and one budget alert.
- **Fallback: Fly Sprites** if Machines cold starts (target < 3 s to a prompt) or volume management turn out painful. It costs more per hour but needs less orchestration code.
- **Still to do hands-on (needs Evan):** create a Fly.io account (Free plan, $5 included usage). Then measure cold start, idle stop, volume persistence and a WebSocket terminal round trip with a 10-line prototype. That closes **Q4**. It isn't needed before week 6 (P1–P4).
