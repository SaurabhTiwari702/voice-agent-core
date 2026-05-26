"""Flow registry. Module-level dict; not thread-safe at startup (single registration phase)."""
from __future__ import annotations
from typing import Any

_REGISTRY: dict[str, Any] = {}


def register_flow(flow: Any) -> None:
    name = getattr(flow, "name", None)
    if not isinstance(name, str) or not name:
        raise ValueError("Flow must have a non-empty `name` string attribute")
    if name in _REGISTRY:
        raise ValueError(f"Flow {name!r} is already registered")
    _REGISTRY[name] = flow


def get_flow(name: str) -> Any:
    if name not in _REGISTRY:
        raise KeyError(f"no flow registered for name={name!r}")
    return _REGISTRY[name]


def list_flows() -> list[str]:
    return sorted(_REGISTRY.keys())


def clear_registry() -> None:
    """Test helper. Do not call from production code."""
    _REGISTRY.clear()
