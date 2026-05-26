"""Flow protocols and supporting types.

Two flow shapes (spec §4.2):
  - SimpleFlow:  one prompt for the whole call
  - PhasedFlow:  multiple prompts swapped mid-call based on detect_phase()

`Skill` is defined here but factory methods live in skills_runtime.py to keep
this module free of agent_skills / livekit imports.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable, Protocol, runtime_checkable


@dataclass
class CallContext:
    """Per-call mutable state. Passed into every Flow hook."""
    call_id: str
    customer_phone: str
    booking_id: str | None = None
    booking_details: dict[str, Any] = field(default_factory=dict)
    template_variables: dict[str, Any] = field(default_factory=dict)
    room_name: str | None = None
    session: Any = None                    # filled by session.py with LiveKit AgentSession
    prompts: Any = None                    # filled by session.py with SimplePrompts / PhasedPrompts
    data: dict[str, Any] = field(default_factory=dict)


@dataclass
class Turn:
    index: int
    role: str                              # "user" | "assistant" | "tool"
    text: str
    timestamp_ns: int


@dataclass
class Transcript:
    session_id: str
    turns: list[Turn] = field(default_factory=list)


@dataclass
class Skill:
    """LLM-callable tool descriptor.

    Construct via Skill.from_agent_skill(name) or Skill.from_callable(fn, description=...)
    defined in skills_runtime.py.
    """
    name: str
    description: str
    kind: str                              # "agent_skill" | "callable"
    callable: Callable | None = None       # for kind="callable"


@runtime_checkable
class Flow(Protocol):
    name: str
    def initial_greeting(self, ctx: CallContext) -> str: ...
    def skills(self) -> list[Skill]: ...
    def on_turn(self, ctx: CallContext, turn: Turn) -> None: ...
    def post_call(self, ctx: CallContext, transcript: Transcript) -> dict: ...


@runtime_checkable
class SimpleFlow(Flow, Protocol):
    def system_prompt(self, ctx: CallContext) -> str: ...


@runtime_checkable
class PhasedFlow(Flow, Protocol):
    def phases(self) -> list[str]: ...
    def initial_phase(self, ctx: CallContext) -> str: ...
    def system_prompt(self, ctx: CallContext, phase: str) -> str: ...
    def detect_phase(self, ctx: CallContext, current_phase: str) -> str: ...
    async def on_phase_change(self, ctx: CallContext, old: str | None, new: str) -> None: ...
