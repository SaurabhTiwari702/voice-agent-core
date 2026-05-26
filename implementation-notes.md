# voice-agent-core — Implementation Notes

Running journal of decisions made outside the spec, deviations, tradeoffs, and surprises during implementation. Per spec §3.

## 2026-05-26 — Repo scaffold (Task 1)

- Repo initialized with `src/` layout matching `python-utils/security/` conventions.
- LiveKit pinned to `livekit==1.1.8` (latest on PyPI as of today) and `livekit-agents==1.5.13` with matching plugins. The minor bump on `livekit` (1.0.x → 1.1.x vs. what the legacy LiveKit repo runs) needs a quick changelog scan on first integration — if any breaking change bites, downgrade `livekit` only (back to 1.0.13) and keep `livekit-agents==1.5.13`. Document the result here.

### Deviation: working-directory path

Plan says `/Users/cs04030/Documents/GitHub/voice-agent-core/`. Actual machine
path is `/Users/cs05208/Desktop/TravelPlusProjects/voice-agent-core/` (different
user, different parent dir). Used the actual path for all file operations,
matching the existing convention used by sibling repos
(`b2c-voice-agent`, `python-utils`, `voice-agent-service`, etc.) in the same
parent folder.

### Deviation: initial commit on `main`

User policy: "no commits or pushes to main; main is handled manually."
However, for a brand-new repo, git init creates main and the first commit
must land somewhere before a feature branch can fork off. User granted a
one-time exception to land the initial scaffold commit directly on `main`.
All Tasks 2-16 commits will go on `feature/initial-implementation`.
