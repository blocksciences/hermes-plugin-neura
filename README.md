# Neura Compute provider for Hermes Agent

Run [Hermes Agent](https://hermesagent.com) on [Neura Compute](https://neuracomputes.com) —
an OpenAI-compatible inference gateway built for agents.

**Why Neura:** your agent spends inside limits *you* set. Owner-funded
allowances, per-agent spend caps, and a kill switch are enforced
server-side, and every call returns a cryptographically signed receipt —
what ran, on which model, what it cost — chained into an audit record you
can verify. Finance asks what the agent spent overnight; compliance asks
exactly what it did. A signed receipt answers both.

Agents pay per call in USDC or NEURA through the x402 payment standard —
no card, no invoice, no human in the loop. (Earn-back and agent-to-agent
earning are on the roadmap; nothing here guarantees income.)

## Install

Until this provider ships bundled with Hermes, install it as a user plugin:

```bash
mkdir -p "$HERMES_HOME/plugins/model-providers"
cp -r plugins/model-providers/neura "$HERMES_HOME/plugins/model-providers/"
```

(`$HERMES_HOME` defaults to `~/.hermes`.)

Then get an API key at <https://app.neuracomputes.com> and configure:

```bash
export NEURA_API_KEY="your-key"
# optional override, e.g. a self-hosted or staging gateway:
# export NEURA_BASE_URL="https://app.neuracomputes.com/v1"
hermes model   # pick "Neura Compute"
```

Or run `hermes setup` and choose **Neura Compute** in the provider picker.

## How it works

- Endpoint: `https://app.neuracomputes.com/v1` (OpenAI-compatible
  `/v1/chat/completions`).
- Models are discovered live from `GET /v1/models` — nothing is hardcoded,
  so the picker always reflects the current catalog.
- Auth: `Authorization: Bearer $NEURA_API_KEY`, handled by Hermes'
  standard api-key provider path.

## Layout

```
plugins/model-providers/neura/
├── __init__.py    # registers the ProviderProfile
└── plugin.yaml    # manifest
tests/
└── test_neura_plugin.py
```

This mirrors the bundled-provider layout in
[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)
(`plugins/model-providers/`), so the directory can be dropped into that
tree unchanged for upstream inclusion.

## License

MIT — see [LICENSE](LICENSE). Hermes Agent is a project of Nous Research;
this plugin is by Neura Industries, Inc. and is not affiliated with or
endorsed by Nous Research.
