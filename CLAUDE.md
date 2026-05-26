# voice-agent-core

Framework library for LiveKit voice agents at FabHotels. Sibling of `b2c-voice-agent`.

**Authoritative architecture:** see the spec at
`../b2c-voice-agent/docs/superpowers/specs/2026-05-19-b2c-voice-agent-review-gathering-design.md`

**This file is intentionally short.** Conventions and architecture live in the spec; runtime gotchas accumulate in `implementation-notes.md`.

## Quick reference

- Two flow shapes: `SimpleFlow` (one prompt) and `PhasedFlow` (phased with prompt swap).
- Slot collection via `voice_agent_core.tasks.collect_slots` — built on LiveKit `AgentTask`.
- Skills via `voice_agent_core.Skill.from_agent_skill(name)` or `Skill.from_callable(fn, description=...)`.
- Mongo collections reused from `voice_agent_service`; data layer in `src/voice_agent_core/data/`.

## Run tests

```bash
pip install -e ".[dev]"
pytest
```
