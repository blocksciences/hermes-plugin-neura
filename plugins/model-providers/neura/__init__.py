"""Neura Compute provider profile.

Neura Compute is an OpenAI-compatible inference gateway built for agents:
owner-set spend allowances and budgets are enforced server-side, and every
call returns a cryptographically signed receipt (what ran, on which model,
what it cost) chained into an audit record.

The profile is declarative, per the Hermes provider contract
(``providers/base.py``): auth, endpoint, and picker metadata only. Model
discovery uses the live ``GET {base_url}/models`` catalog; no model IDs are
hardcoded, so the picker can never silently route to a retired model.
"""

from providers import register_provider
from providers.base import ProviderProfile

neura = ProviderProfile(
    name="neura",
    aliases=("neura-compute", "neuracompute"),
    display_name="Neura Compute",
    description=(
        "Neura Compute — agent inference with owner-set spend limits "
        "and a signed receipt on every call"
    ),
    signup_url="https://app.neuracomputes.com",
    env_vars=("NEURA_API_KEY", "NEURA_BASE_URL"),
    base_url="https://app.neuracomputes.com/v1",
    auth_type="api_key",
    # Attribution headers so Neura can see Hermes-originated traffic.
    default_headers={
        "HTTP-Referer": "https://hermes-agent.nousresearch.com",
        "X-Title": "Hermes Agent",
    },
    # Empty on purpose: the live /models catalog is the source of truth.
    # Auxiliary tasks fall back to the main model until a cheap-tier
    # default is pinned against the live catalog.
    default_aux_model="",
    fallback_models=(),
)

register_provider(neura)
