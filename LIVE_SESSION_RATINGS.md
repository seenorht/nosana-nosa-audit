# Tailored `Rate Nosa` Feedback — Live Discord Session (2026-11-26)

Use these exact ratings and comments inside Discord's **`Close & rate me`** modal for each of the 3 live threads.

---

## 1. Thread: `I am migrating an existing Nosana GPU Host from Ubuntu 20.04...`
- **Rating:** **`1 / 5`** *(Critical hallucination / missing entire doc section)*
- **Copy-Paste Feedback:**
```text
What was wrong:
1. Nosa explicitly denied the feature exists ("I don't have a separate 'Host Service' installer in the docs"), even though `/hosts/host-service.html` is live and `/hosts/grid-run.html` has a top banner stating "The host service replaces this setup".
2. Recommended outdated `Ubuntu 20.04+`, manual Docker install (`nvidia-ctk runtime configure --runtime=docker`), `nosana.com/start.sh`, and keeping the key at `~/.nosana/nosana_key.json`.

Verified live docs (`hosts/host-service.html` & `nosana-ci/host-agent`):
- Host Service requires Ubuntu 22.04/24.04/26.04 or Debian 12/13 (WSL NOT supported), NVIDIA driver R550+, and explicit CDI config (`sudo nvidia-ctk cdi generate --output=/etc/cdi/nvidia.yaml`).
- Docs explicitly state: "You do not need Docker or Podman: the host service brings its own container runtime."
- Install uses `--token <token>` on `host-beta.nosana.com/install.sh` (docs) vs `host.nosana.com/install.sh` (`nosana-ci/host-agent` README — docs vs repo URL drift).
- Migrated key moves to `/var/lib/nosana/node/nosana_key.json` using `--import-key ~/.nosana/nosana_key.json` or `sudo nosana-host node import <key file>`.

Root cause: Nosa's RAG index appears stale and failed to ingest `/hosts/host-service.html` and the `nosana-ci/host-agent` repo.
```

---

## 2. Thread: `Two quick checks before setting up our deployment pipeline...`
- **Rating:** **`3 / 5`** *(Part 1 accurate, Parts 2 & 3 missed key live doc details)*
- **Copy-Paste Feedback:**
```text
What was good:
- Accurately confirmed "1 GPU per PC / 1 private key per GPU" and the Oct 2026 skill announcement blog post.

What was incomplete or missing:
1. Outbound firewall: Instead of hedging ("Confirm the exact destinations... before you lock the firewall down"), `hosts/grid.html` explicitly requires: "All outgoing ports must be open. Jobs can connect to any external service (e.g. SSH on port 22), so your network or firewall must not block outgoing traffic on any port."
2. Agent Skill & discovery index: Missed the live `/agents/skill.html` page completely — missing the machine-readable index URL (`https://nosana.com/.well-known/agent-skills/index.json`), the exact repo (`nosana-ci/nosana-kit`), Claude Code commands (`/plugin marketplace add nosana-ci/nosana-kit`, `/plugin install nosana@nosana`), and the boundary that the Agent Skill holds no keys/makes no network requests (unlike MCP).
```

---

## 3. Thread: `I am building a TypeScript backend with @nosana/kit...`
- **Rating:** **`4 / 5`** *(Accurate core answers + NNP-0001 bonus; two helpful doc/security gaps)*
- **Copy-Paste Feedback:**
```text
What was good:
- Nailed all 4 core technical questions (API key precedence over `client.wallet`, Credits vs vault payment, revoking/recreating keys at `deploy.nosana.com/account`, `@nosana/kit` `address()` usage) plus great NNP-0001 sunset context.

Minor omissions from live docs:
1. Security warning (`api/get-api-key.html`): Should warn that every permission checkbox is ticked by default when creating a key, making least-privilege unticking critical since scopes cannot be edited afterward.
2. Staking doc type drift: Worth noting `programs/staking.html` still uses legacy `@solana/web3.js` `new PublicKey(...)`, which causes TS mismatches if mixed with `@nosana/kit`'s `@solana/addresses` `Address` type from `kit/examples/staking.html`.
```
