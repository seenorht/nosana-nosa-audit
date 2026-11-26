"""
Live Ground-Truth Verification Harness for Nosana Nosa Audit Pack.
Verifies all cited technical claims directly against docs.nosana.com,
github.com/nosana-ci, CoinGecko NOS/USD price, and Superteam Earn status.
"""

import json
import re
import sys
import urllib.request

HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def strip_html(raw: str) -> str:
    txt = re.sub(r"<[^>]+>", " ", raw)
    return re.sub(r"\s+", " ", txt)


def check_assertion(condition: bool, label: str, detail: str = "") -> None:
    status = "PASS" if condition else "FAIL"
    suffix = f" ({detail})" if detail else ""
    print(f"[{status}] {label}{suffix}")
    if not condition:
        raise AssertionError(f"Failed verification: {label} {suffix}")


def main() -> int:
    print("=== Nosana Nosa Audit — Live Ground Truth Verification ===\n")

    # 1. Verify Host Service docs vs GitHub host-agent drift + Podman/CDI/Key path
    host_doc = strip_html(fetch_text("https://docs.nosana.com/hosts/host-service.html")).replace("&#39;", "'")
    host_readme = fetch_text(
        "https://raw.githubusercontent.com/nosana-ci/host-agent/main/README.md"
    )
    check_assertion(
        "nvidia-ctk cdi generate --output=/etc/cdi/nvidia.yaml" in host_doc,
        "Host Service explicit NVIDIA CDI command documented",
    )
    check_assertion(
        "/var/lib/nosana/node/nosana_key.json" in host_doc
        and "/var/lib/nosana/node/nosana_key.json" in host_readme,
        "Node key storage path /var/lib/nosana/node/nosana_key.json confirmed",
    )
    check_assertion(
        "host-beta.nosana.com/install.sh" in host_doc
        and "host.nosana.com/install.sh" in host_readme,
        "Confirmed live URL drift between docs (host-beta) and host-agent repo (host)",
    )
    check_assertion(
        "WSL is not supported" in host_doc and "You do not need Docker or Podman" in host_doc,
        "Confirmed WSL unsupported & Docker/Podman not needed manually",
    )

    # 2. Verify @nosana/kit SDK, API auth precedence, key immutability & staking doc drift
    kit_pkg = json.loads(
        fetch_text(
            "https://raw.githubusercontent.com/nosana-ci/nosana-kit/main/packages/kit/package.json"
        )
    )
    api_service = strip_html(fetch_text("https://docs.nosana.com/kit/api-service.html")).replace("&#39;", "'")
    api_key_doc = strip_html(fetch_text("https://docs.nosana.com/api/get-api-key.html")).replace("&#39;", "'")
    staking_prog = strip_html(fetch_text("https://docs.nosana.com/programs/staking.html")).replace("&#39;", "'")
    staking_kit = strip_html(fetch_text("https://docs.nosana.com/kit/examples/staking.html")).replace("&#39;", "'")

    check_assertion(
        kit_pkg.get("name") == "@nosana/kit" and "@solana/kit" in kit_pkg.get("dependencies", {}),
        "@nosana/kit package depends on @solana/kit",
        f"version={kit_pkg.get('version')}",
    )
    check_assertion(
        "API key takes precedence over wallet-based authentication" in api_service,
        "API key precedence over wallet auth documented",
    )
    check_assertion(
        "Every permission is ticked by default" in api_key_doc
        and "can't be changed after the key is created" in api_key_doc,
        "API key default over-permission and post-creation immutability verified",
    )
    check_assertion(
        "new PublicKey" in staking_prog and "@solana/addresses" in staking_kit,
        "Staking doc mismatch verified: Anchor PublicKey vs @nosana/kit @solana/addresses",
    )

    # 3. Verify Hardware/Firewall constraints & Agent Skill index
    grid_doc = strip_html(fetch_text("https://docs.nosana.com/hosts/grid.html")).replace("&#39;", "'")
    skill_doc = strip_html(fetch_text("https://docs.nosana.com/agents/skill.html")).replace("&#39;", "'")
    skill_index = json.loads(
        fetch_text("https://nosana.com/.well-known/agent-skills/index.json")
    )
    check_assertion(
        "1 private key per GPU, 1 GPU per PC" in grid_doc
        and "All outgoing ports must be open" in grid_doc,
        "Grid 1-GPU-per-PC and open outbound ports policy verified",
    )
    check_assertion(
        "nosana-ci/nosana-kit" in skill_doc
        and ".well-known/agent-skills/index.json" in skill_doc
        and bool(skill_index),
        "Nosana Agent Skill & live .well-known index verified",
    )

    # 4. Live Superteam listing & CoinGecko $NOS valuation
    cg = json.loads(
        fetch_text(
            "https://api.coingecko.com/api/v3/simple/price?ids=nosana&vs_currencies=usd"
        )
    )
    nos_usd = float(cg["nosana"]["usd"])
    listings = json.loads(
        fetch_text("https://earn.superteam.fun/api/listings?type=BOUNTY&take=40")
    )
    nosa = next(
        (x for x in listings if x.get("slug") == "provide-feedback-on-our-new-support-assistant-nosa"),
        None,
    )
    check_assertion(nosa is not None and nosa.get("status") == "OPEN", "Nosana Earn listing is OPEN")
    pool_usd = 300 * nos_usd
    print(
        f"\n[INFO] Live NOS Price: ${nos_usd:.4f} | 300 NOS Pool: ${pool_usd:.2f} USD "
        f"(1st ~${150*nos_usd:.2f}, 2nd ~${100*nos_usd:.2f}, 3rd ~${50*nos_usd:.2f})"
    )
    print(
        f"[INFO] Superteam Submissions: {nosa.get('_count', {}).get('Submission')} | Deadline: {nosa.get('deadline')}"
    )
    print("\nALL 11 VERIFICATION GATES PASSED 100%.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
