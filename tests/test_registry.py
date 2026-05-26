import pytest
from voice_agent_core.registry import register_flow, get_flow, list_flows, clear_registry


@pytest.fixture(autouse=True)
def _reset():
    clear_registry()
    yield
    clear_registry()


def test_register_and_lookup():
    class _F:
        name = "alpha"
    f = _F()
    register_flow(f)
    assert get_flow("alpha") is f
    assert list_flows() == ["alpha"]


def test_register_duplicate_raises():
    class _F:
        name = "beta"
    register_flow(_F())
    with pytest.raises(ValueError, match="already registered"):
        register_flow(_F())


def test_lookup_unknown_raises():
    with pytest.raises(KeyError, match="no flow registered"):
        get_flow("nope")


def test_register_rejects_flow_with_no_name():
    class _F:
        pass
    with pytest.raises(ValueError, match="must have a non-empty `name`"):
        register_flow(_F())
