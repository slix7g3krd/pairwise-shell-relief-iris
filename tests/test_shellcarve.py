import pytest
import imaging.shellcarve as mod

CASES = [
    ("shc_iridescent_polar", (1,)),
    ("shc_shell_backproject", (1,)),
    ("shc_focus_fuse", (1,)),
    ("shc_seam_correlate", (1,)),
    ("shc_flaw_classify", (1,)),
    ("shc_carve_shadow", (1,)),
    ("load_shellcarve", (1,)),
    ("build_shellcarve", (1,)),
    ("render_shellcarve", (1,)),
    ("validate_shellcarve", (1,)),
    ("metrics_shellcarve", (1,)),
    ("audit_shellcarve", (1,)),
    ("fallback_shellcarve", (1,)),
    ("determinism_shellcarve", (1,)),
    ("replay_shellcarve", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
