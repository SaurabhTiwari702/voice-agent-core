# voice-agent-core

FabHotels voice-agent framework. Pure library — no Dockerfile, no app code. Consumed by `b2c-voice-agent` and any future voice-agent app repo.

See the design spec:
`b2c-voice-agent/docs/superpowers/specs/2026-05-19-b2c-voice-agent-review-gathering-design.md` — sections §3 and §4 cover this library.

## Install (local dev)

```bash
pip install -e /path/to/voice-agent-core
```

## Use

```python
from voice_agent_core import register_flow, run_agent

class MyFlow:
    name = "my_flow"
    # ... implement SimpleFlow or PhasedFlow protocol

register_flow(MyFlow())
run_agent()
```

See `b2c-voice-agent/src/b2c_voice_agent/agent.py` for a concrete example.
