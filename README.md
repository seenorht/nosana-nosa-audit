# Nosana `@Nosa` Support Assistant — Live Technical QA & Documentation Drift Audit

> **Contributor:** `@seenorht` (GitHub) | **Discord:** `see_north`  
> **Target Bounty:** [Provide Feedback on our new Support Assistant Nosa](https://earn.superteam.fun/listings/bounties/provide-feedback-on-our-new-support-assistant-nosa)  
> **Audit Date:** `2026-11-26`

---

## 1. Rated Discord Threads (`#❓│ask-nosa`)

All 3 diagnostic conversations were conducted live in Nosana's Discord (`#ask-nosa`), verified against `docs.nosana.com` / `github.com/nosana-ci`, and reviewed via **Close & rate me**:

| # | Audit Topic | Discord Thread Link | Core Verification Finding |
| :-: | :--- | :--- | :--- |
| **1** | **GPU Host Service Migration (Ubuntu 24.04 + RTX 4090)** | [Open Thread 1](https://discord.com/channels/236263424676331521/1575599820222103564) | **Rated `1 ⭐` (Critical Miss)** — `@Nosa` explicitly denied the Host Service installer exists, recommending outdated Docker + `start.sh` + `~/.nosana/nosana_key.json` instead of `hosts/host-service.html` + bundled Podman + `/var/lib/nosana/node/nosana_key.json` + NVIDIA CDI config |
| **2** | **`@nosana/kit` Auth Precedence, Credits, API Key Scopes & `stake.get`** | [Open Thread 2](https://discord.com/channels/236263424676331521/1575599895266467901) | **Strong Core + Minor Security/Type Gaps** — Correctly identified API-key precedence, Credits billing, immutable scopes, `address()`, and NNP-0001 sunset; omitted default-all-permissions security warning (`api/get-api-key.html`) and `@solana/web3.js` `PublicKey` drift in `programs/staking.html` |
| **3** | **Multi-GPU Host Rules, Outbound Firewall & Agent Skill Index** | [Open Thread 3](https://discord.com/channels/236263424676331521/1575599936182034535) | **Partial Answer + Missing Official Skill Index** — Correctly confirmed 1 GPU per PC/key; hedged on firewall instead of citing explicit `hosts/grid.html` rule ("all outgoing ports must be open"), and missed `agents/skill.html`, `/plugin install nosana@nosana`, and `https://nosana.com/.well-known/agent-skills/index.json` |

---

## 2. High-Impact Findings for the Nosana Engineering Team

### A. Root Cause: Stale RAG Knowledge-Base Crawl Snapshot
Both `learn.nosana.com/hosts/host-service.html` and `docs.nosana.com/hosts/host-service.html` are live (`HTTP 200`), and `hosts/grid-run.html` includes a top banner stating *"The host service replaces this setup"*. However, `@Nosa` explicitly responded:
> *"I don't have a separate 'Host Service' installer in the docs, so if you saw that name somewhere, confirm it in the host support channels before deviating."*

**Impact:** GPU hosts migrating to Ubuntu 24.04 are instructed to install Docker manually (`--runtime=docker`), run legacy `nosana.com/start.sh`, and leave keys at `~/.nosana/nosana_key.json` instead of following the Host Service flow (`/var/lib/nosana/node/nosana_key.json`, `--import-key`, `sudo nvidia-ctk cdi generate --output=/etc/cdi/nvidia.yaml`, no manual Docker/Podman).

### B. Documentation vs Repository Drift Discovered During Audit
1. **Install URL mismatch:** `docs.nosana.com/hosts/host-service.html` instructs users to fetch `https://host-beta.nosana.com/install.sh`, while `nosana-ci/host-agent` `README.md` (`main` branch) specifies `https://host.nosana.com/install.sh`.
2. **SDK type mismatch in Staking docs:** `docs.nosana.com/kit/examples/staking.html` uses `@nosana/kit` (`v2.24.6`) + `@solana/addresses` `address(...)`, while `docs.nosana.com/programs/staking.html` still prints legacy Anchor `new PublicKey(...)` (`@solana/web3.js`).
3. **Missing Agent Skill discovery path:** `@Nosa` knew about the October 2026 blog announcement for Claude Code but missed the official `/agents/skill.html` guide, plugin commands (`/plugin marketplace add nosana-ci/nosana-kit`, `/plugin install nosana@nosana`), and machine-readable index (`https://nosana.com/.well-known/agent-skills/index.json`).

---

## 3. Repository Contents & Live Ground-Truth Verification

* [`probes_and_audit.md`](./probes_and_audit.md) — Surgical probe prompts, ground-truth doc citations, and diagnostic rubric.
* [`LIVE_SESSION_RATINGS.md`](./LIVE_SESSION_RATINGS.md) — Diagnostic feedback & scoring notes submitted in `#ask-nosa`.
* [`verify_nosana_ground_truth.py`](./verify_nosana_ground_truth.py) — Automated Python harness verifying all **11/11** live documentation and SDK assertions against `docs.nosana.com` and `github.com/nosana-ci`.

Run verification locally:
```bash
python verify_nosana_ground_truth.py
```
