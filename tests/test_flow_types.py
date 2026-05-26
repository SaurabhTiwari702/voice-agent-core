"""Verify Flow / SimpleFlow / PhasedFlow protocols, plus CallContext, Turn, Transcript, Skill dataclasses."""
import pytest
from voice_agent_core.flow import (
    CallContext, Turn, Transcript, Skill,
    Flow, SimpleFlow, PhasedFlow,
)


def test_callcontext_has_data_dict():
    ctx = CallContext(call_id="c1", customer_phone="+919000000001", booking_id="b1")
    assert ctx.data == {}
    ctx.data["x"] = 1
    assert ctx.data["x"] == 1


def test_turn_dataclass():
    t = Turn(index=0, role="user", text="hello", timestamp_ns=1)
    assert t.role == "user"


def test_transcript_dataclass():
    tr = Transcript(session_id="s1", turns=[
        Turn(index=0, role="user", text="hi", timestamp_ns=1),
    ])
    assert len(tr.turns) == 1


def test_simple_flow_protocol_recognizes_implementation():
    class _F:
        name = "x"
        def initial_greeting(self, ctx): return "hi"
        def system_prompt(self, ctx): return "be helpful"
        def skills(self): return []
        def on_turn(self, ctx, turn): pass
        def post_call(self, ctx, transcript): return {}
    f = _F()
    assert isinstance(f, SimpleFlow)
    assert not hasattr(f, "detect_phase")


def test_phased_flow_protocol_recognizes_implementation():
    class _P:
        name = "y"
        def initial_greeting(self, ctx): return "hi"
        def phases(self): return ["a", "b"]
        def initial_phase(self, ctx): return "a"
        def system_prompt(self, ctx, phase): return f"prompt {phase}"
        def detect_phase(self, ctx, current_phase): return current_phase
        async def on_phase_change(self, ctx, old, new): pass
        def skills(self): return []
        def on_turn(self, ctx, turn): pass
        def post_call(self, ctx, transcript): return {}
    p = _P()
    assert isinstance(p, PhasedFlow)
    assert hasattr(p, "detect_phase")
