# Surgical `@Nosa` Discord Probes & Verified Ground-Truth Audit Pack

All ground-truth answers below were verified live on **2026-11-26** directly against `docs.nosana.com` and `github.com/nosana-ci/*` (`host-agent`, `nosana-kit`).

> **Golden Rule from Nosana Judging Criteria:**  
> *"The number of questions asked will not be considered. One detailed rating counts more than many short ones."*  
> Only report errors or omissions that **actually appear** in `@Nosa`'s reply during your Discord session — never blindly paste a generic template without checking what `@Nosa` missed or got wrong.

---

## Probe 1 — Host Service Migration, Docker vs Bundled Runtime, Key Path & Script URL Drift

### Copy-Paste Prompt for Discord (`#ask-nosa`):
```text
@Nosa I am migrating an existing Nosana GPU Host from Ubuntu 20.04 (running via start.sh and Docker) onto a fresh Ubuntu 24.04 machine with RTX 4090 using the new Host Service. What exact OS/driver/container requirements do I need, what is the exact install URL, where is the node key stored before vs after migration, and do I need to install Docker or Podman manually?
```

### Verified Ground Truth (Check `@Nosa`'s reply against these 6 facts):
1. **Docker/Podman NOT needed:** The new Host Service bundles its own **Podman** container runtime into `/var/lib/nosana/runtime/<version>`. You do **not** install Docker or Podman manually (`https://docs.nosana.com/hosts/host-service.html` & `nosana-ci/host-agent`).
2. **Required Drivers + Explicit CDI Config:** Requires **Ubuntu 22.04 / 24.04 / 26.04 or Debian 12/13 (x86-64, WSL NOT supported)**, NVIDIA driver **R550 or newer**, NVIDIA Container Toolkit, AND generating the CDI spec explicitly:  
   `sudo nvidia-ctk cdi generate --output=/etc/cdi/nvidia.yaml`
3. **Node Key Path & Migration Command:** Legacy installs stored keys at `~/.nosana/nosana_key.json`, whereas the Host Service creates/uses **`/var/lib/nosana/node/nosana_key.json`**. To migrate and preserve market registration, pass `--import-key ~/.nosana/nosana_key.json` during install or run `sudo nosana-host node import <key file>` (plus disable old `start.sh` auto-restart scripts).
4. **Live Doc-vs-Repo URL Drift (High-Value Original Finding!):** `docs.nosana.com/hosts/host-service.html` instructs users to fetch `https://host-beta.nosana.com/install.sh`, whereas `nosana-ci/host-agent` README (updated Nov 25, 2026) documents `https://host.nosana.com/install.sh`. Also `hosts/grid.html` & `grid-run.html` still reference Ubuntu 20.04 and manual Docker setup while `host-service.html` restricts to 22.04+.

### Diagnostic Feedback Template (Fill in the checked items based on Nosa's reply):
```text
What was good: [Note if Nosa gave the high-level migration flow correctly.]

What was wrong or outdated:
- [Check if Nosa told you to install Docker Engine / use Ubuntu 20.04 -> Outdated! Per docs.nosana.com/hosts/host-service.html, host-service requires Ubuntu 22.04/24.04/26.04 or Debian 12/13 (no WSL) and bundles its own Podman runtime — users should NOT install Docker/Podman.]
- [Check if Nosa gave the wrong key path (`~/.nosana/nosana_key.json`) without noting the new path `/var/lib/nosana/node/nosana_key.json`.]

What was missing:
- Missing mandatory CDI setup step for NVIDIA Container Toolkit: `sudo nvidia-ctk cdi generate --output=/etc/cdi/nvidia.yaml` and minimum driver R550+.
- Missing explicit migration flag (`--import-key ~/.nosana/nosana_key.json` or `sudo nosana-host node import <key file>`) and warning to disable legacy `start.sh` services.
- Note on docs drift: `docs.nosana.com/hosts/host-service.html` cites `host-beta.nosana.com/install.sh` while `nosana-ci/host-agent` README uses `host.nosana.com/install.sh` (Nosa did not clarify which endpoint is canonical).
```

---

## Probe 2 — `@nosana/kit` Auth Precedence, Credits vs NOS, API Key Scope Lock & Legacy `@solana/web3.js` Drift

### Copy-Paste Prompt for Discord (`#ask-nosa`):
```text
@Nosa I am building a TypeScript backend with `@nosana/kit` to deploy GPU jobs and read staking accounts. If I pass both `api: { apiKey }` and configure `client.wallet` on `createNosanaClient`, which auth method wins and how are jobs paid for? Can I edit an API key's permissions later if I forgot to uncheck spend scopes, and how should I pass addresses into `client.stake.get()`?
```

### Verified Ground Truth (Check `@Nosa`'s reply against these 5 facts):
1. **SDK Name & Version:** Official SDK is **`@nosana/kit`** (currently `v2.24.6`), built on **`@solana/kit`** (`@solana/addresses`) — NOT legacy `@nosana/sdk` / `new Client(...)`, and requires **Node.js 20.18+** (`https://docs.nosana.com/agents/skill.html`).
2. **Auth Precedence & Billing Separation (`docs.nosana.com/kit/api-service.html` & `credits.html`):** When `apiKey` is provided, **API key authentication takes precedence** over wallet-based auth, and deployments consume **account Credits** (`assignedCredits`, `reservedCredits`, `settledCredits`) rather than direct on-chain wallet `$NOS`.
3. **API Key Immutability & Default Over-Privilege (`docs.nosana.com/api/get-api-key.html`):** Every permission is ticked by default when creating an API key, and **permissions CANNOT be changed after creation** — you must revoke/create a new key with scoped permissions.
4. **`@solana/addresses` Typing + Staking Doc Drift:** `@nosana/kit`'s `client.stake.get(address("..."))` requires `Address` from `@nosana/kit` / `@solana/addresses` (`docs.nosana.com/kit/examples/staking.html`), whereas `docs.nosana.com/programs/staking.html` still shows legacy Anchor `new PublicKey('nosScmHY2uR24Zh751PmGj9ww9QRNHewh9H59AfrTJE')` from `@solana/web3.js`.

### Diagnostic Feedback Template:
```text
What was good: [Note accurate parts, e.g., mentioning @nosana/kit or createNosanaClient.]

What was wrong or missing:
- Auth precedence & payment rail: Per `docs.nosana.com/kit/api-service.html` and `api/credits.html`, API key auth takes precedence over wallet auth when both are configured, billing via account Credits (`assignedCredits`/`reservedCredits`) instead of wallet-signed on-chain job funding.
- Security/API key immutability: Per `docs.nosana.com/api/get-api-key.html`, all scopes are ticked by default and cannot be edited post-creation — users must revoke and create a new key.
- Address type & doc drift: `client.stake.get()` expects `@solana/addresses` `Address` (`docs.nosana.com/kit/examples/staking.html`), whereas `programs/staking.html` still prints legacy `@solana/web3.js` `new PublicKey(...)`. Nosa failed to warn against mixing `@solana/web3.js` PublicKey types with `@nosana/kit`.
```

---

## Probe 3 — Host Hardware & Networking Limits + Coding Agent Integration Options

### Copy-Paste Prompt for Discord (`#ask-nosa`):
```text
@Nosa Two quick checks before setting up our deployment pipeline: (1) Can I register 2 RTX 4090 GPUs inside one Linux PC under a single node private key, or restrict outbound firewall ports if I only run inference? (2) If I want an AI coding agent like Claude Code to generate correct `@nosana/kit` deployments, should I point it only to REST docs or is there an official Agent Skill / discovery index?
```

### Verified Ground Truth (Check `@Nosa`'s reply against these 3 facts):
1. **1 Key = 1 GPU = 1 PC + All Outbound Ports Open (`docs.nosana.com/hosts/grid.html`):** Nosana officially states **"supports 1 private key per GPU, 1 GPU per PC"** and **"All outgoing ports must be open"** (jobs can reach arbitrary external ports such as SSH port 22, so blocking outbound firewall traffic breaks host eligibility; minimum RAM `12GB+` / at least GPU VRAM, `256GB+ NVMe` recommended up to `1TB`, `100 Mb/s` down / `50 Mb/s` up min).
2. **Official Nosana Agent Skill (`docs.nosana.com/agents/skill.html`):** Exists inside `nosana-ci/nosana-kit`! Users can install it via Claude Code marketplace (`/plugin marketplace add nosana-ci/nosana-kit`, `/plugin install nosana@nosana`), copy `skills/nosana` (`SKILL.md` + `reference/`), or query the machine-readable discovery index at **`https://nosana.com/.well-known/agent-skills/index.json`**.
3. **Clear Boundary (Skill vs MCP vs Kit vs REST):** Agent Skill gives coding agents procedural `@nosana/kit` rules (Node 20.18+) without making network requests or holding credentials; MCP gives live authenticated tool execution; `@nosana/kit` is for typed TS apps; REST API is for HTTP integration.

### Diagnostic Feedback Template:
```text
What was good: [Note correct hardware specs or MCP mentions.]

What was wrong or missing:
- Hardware/Firewall constraints (`docs.nosana.com/hosts/grid.html`): Must state explicitly that Nosana supports 1 private key per GPU / 1 GPU per PC and requires ALL outgoing ports to remain open (e.g., outbound SSH port 22).
- Official Agent Skill discovery (`docs.nosana.com/agents/skill.html`): Missing exact Agent Skill install (`nosana-ci/nosana-kit`, `/plugin install nosana@nosana`), distinction between MCP (live tools) vs Skill (procedural docs, no credentials/network), and the machine-readable discovery URL `https://nosana.com/.well-known/agent-skills/index.json`.
```
