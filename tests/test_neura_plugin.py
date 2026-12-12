"""Load test for the Neura provider plugin.

Stubs the two Hermes modules the plugin imports (``providers`` and
``providers.base``) with a minimal ProviderProfile dataclass mirroring the
documented contract fields, then imports the plugin exactly as Hermes
discovery does and asserts the registered profile.

Run: python3 -m pytest tests/  (or plain: python3 tests/test_neura_plugin.py)
"""

import importlib.util
import sys
import types
from dataclasses import dataclass, field
from pathlib import Path

PLUGIN = (
    Path(__file__).resolve().parents[1]
    / "plugins" / "model-providers" / "neura" / "__init__.py"
)

registered = []


@dataclass
class ProviderProfile:
    name: str
    api_mode: str = "chat_completions"
    aliases: tuple = ()
    display_name: str = ""
    description: str = ""
    signup_url: str = ""
    env_vars: tuple = ()
    base_url: str = ""
    models_url: str = ""
    auth_type: str = "api_key"
    fallback_models: tuple = ()
    default_headers: dict = field(default_factory=dict)
    default_aux_model: str = ""


def load_plugin():
    providers = types.ModuleType("providers")
    providers.register_provider = registered.append
    base = types.ModuleType("providers.base")
    base.ProviderProfile = ProviderProfile
    providers.base = base
    sys.modules["providers"] = providers
    sys.modules["providers.base"] = base
    spec = importlib.util.spec_from_file_location("neura_plugin", PLUGIN)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_registers_neura_profile():
    registered.clear()
    load_plugin()
    assert len(registered) == 1
    p = registered[0]
    assert p.name == "neura"
    assert "neura-compute" in p.aliases
    assert p.display_name == "Neura Compute"
    assert p.base_url == "https://app.neuracomputes.com/v1"
    assert p.env_vars == ("NEURA_API_KEY", "NEURA_BASE_URL")
    assert p.auth_type == "api_key"
    assert p.api_mode == "chat_completions"
    # Live catalog is the source of truth; nothing hardcoded to rot.
    assert p.fallback_models == ()
    assert p.default_aux_model == ""


def test_plugin_yaml_manifest():
    yaml_path = PLUGIN.parent / "plugin.yaml"
    text = yaml_path.read_text()
    for needle in ("name: neura-provider", "kind: model-provider", "version:"):
        assert needle in text


if __name__ == "__main__":
    test_registers_neura_profile()
    test_plugin_yaml_manifest()
    print("OK: neura plugin registers a valid ProviderProfile")
