#!/usr/bin/env python3
"""Generate Figure 4: Exact SPDX license & fork accounting of 54 NOAA-ORR-ERD repos."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch


def main() -> None:
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.8})

    repos = json.loads(Path("data/noaa_orr_erd_inventory.json").read_text(encoding="utf-8"))
    total = len(repos)
    orig_counts = Counter(r["license_spdx"] for r in repos if not r["fork"])
    fork_counts = Counter(r["license_spdx"] for r in repos if r["fork"])

    order = ["None", "NOASSERTION", "BSD-3-Clause", "CC0-1.0", "MIT", "BSD-2-Clause"]
    orig_vals = [orig_counts[k] for k in order]
    fork_vals = [fork_counts[k] for k in order]

    archived = sum(1 for r in repos if r["archived"])
    pushed_2026 = sum(1 for r in repos if (r["pushed_at"] or "").startswith("2026"))
    pushed_dec2026 = sum(1 for r in repos if (r["pushed_at"] or "").startswith("2026-12"))

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(11.8, 4.9), dpi=300, gridspec_kw={"width_ratios": [1.15, 1.0]}
    )
    fig.patch.set_facecolor("white")

    y_pos = list(range(len(order)))[::-1]
    ax1.barh(y_pos, orig_vals, color="#0072B2", edgecolor="#0F172A", lw=0.4,
             label=f"Original Non-Forks ({sum(orig_vals)})")
    ax1.barh(y_pos, fork_vals, left=orig_vals, color="#E69F00", edgecolor="#0F172A", lw=0.4,
             label=f"Forked Repositories ({sum(fork_vals)})")

    for y, o, f in zip(y_pos, orig_vals, fork_vals):
        tot = o + f
        ax1.text(tot + 0.4, y, f"{tot}  ({o} orig, {f} fork)", va="center", ha="left",
                 fontsize=8.0, fontweight="bold", color="#0F172A")

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(order, fontsize=8.6, fontweight="bold")
    ax1.set_xlim(0, 27.5)
    ax1.set_xlabel("Repository Count (Out of 54 Public NOAA-ORR-ERD Repos)", fontsize=8.8)
    ax1.set_title("A. GitHub SPDX License & Fork Status (Dec 26, 2026)",
                  fontsize=10.2, fontweight="bold", color="#0F172A", pad=8)
    ax1.grid(axis="x", ls=":", color="#CBD5E1")
    ax1.legend(loc="lower right", fontsize=8.0, frameon=True, facecolor="white", edgecolor="#CBD5E1")

    # Panel B: Boundary summary
    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_title("B. Open-Source Portfolio vs. Non-Public ERMA Boundary",
                  fontsize=10.2, fontweight="bold", color="#0F172A", pad=8)

    cards = [
        (0.74, 0.205, "#EFF6FF", "#0072B2",
         f"Public Scientific Modeling & Data Portfolio ({total} Repos)",
         f"• {sum(orig_vals)} originals / {sum(fork_vals)} forks; {archived} archived; {pushed_2026} pushed 2026 ({pushed_dec2026} in December)\n"
         "• Key tools: PyGnome, gridded (CC0-1.0), WebGnomeAPI/Client,\n"
         "  PyNUCOS, libgoods, tap-viewer-api, adios_oil_database (internal sync)"),
        (0.50, 0.205, "#ECFDF5", "#009E73",
         "Companion Open AIS & Spatial Foundations",
         "• schwehr/libais (Apache-2.0 LICENSE; active Dec 6, 2026, 267 stars)\n"
         "• ERMA web client uses OpenLayers; documented backend uses PostGIS/MapServer"),
        (0.26, 0.205, "#FFF7ED", "#D55E00",
         "Non-Public ERMA Core & Commercial Server Coupling",
         "• 0 ERMA web-UI or API repos in sampled public GitHub orgs\n"
         "• ERMA 5.7 relies on OR&R Esri server + Survey123/QuickCapture/Field Maps\n"
         "• Live SPA embeds arcgis_server_authentication alongside RBAC admin flags"),
        (0.02, 0.205, "#F8FAFC", "#475569",
         "Metadata Hygiene & SHARE IT Act (PL 118-187) Implications",
         f"• {orig_counts['None']+fork_counts['None']} 'None' + {orig_counts['NOASSERTION']+fork_counts['NOASSERTION']} 'NOASSERTION' SPDX tags need normalization\n"
         "• PL 118-187 requires private or public storage + code metadata\n"
         "  (subject to Sec. 4 security/FOIA exemptions)"),
    ]
    for y, h, bg, ec, hdr, body in cards:
        ax2.add_patch(FancyBboxPatch((0.02, y), 0.96, h, boxstyle="round,pad=0.012",
                                     facecolor=bg, edgecolor=ec, lw=1.4))
        ax2.text(0.04, y + h - 0.022, hdr, ha="left", va="top",
                 fontsize=8.3, fontweight="bold", color="#0F172A")
        ax2.text(0.04, y + h - 0.068, body, ha="left", va="top",
                 fontsize=7.3, linespacing=1.22, color="#1E293B")

    plt.tight_layout()
    out = Path("figures/fig-oss-ecosystem.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
