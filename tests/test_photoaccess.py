import pytest
import mobile.photoaccess as mod

CASES = [
    ("paa_minimal_request", (1,)),
    ("paa_selected_set", (1,)),
    ("paa_change_listen", (1,)),
    ("paa_live_status", (1,)),
    ("paa_deny_guide", (1,)),
    ("paa_access_token", (1,)),
    ("load_photoaccess", (1,)),
    ("build_photoaccess", (1,)),
    ("render_photoaccess", (1,)),
    ("validate_photoaccess", (1,)),
    ("metrics_photoaccess", (1,)),
    ("audit_photoaccess", (1,)),
    ("fallback_photoaccess", (1,)),
    ("determinism_photoaccess", (1,)),
    ("replay_photoaccess", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
