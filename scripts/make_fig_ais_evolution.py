#!/usr/bin/env python3
"""Generate Figure 3: 2010 Venice LA NAIS histogram and 2026 sensing layers."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter


def load_histogram(path: Path) -> tuple[list[float], list[float]]:
    xs, ys = [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        xs.append(float(parts[0]))
        ys.append(float(parts[1]))
    return xs, ys


def main() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.8,
    })

    dists, counts = load_histogram(Path("data/venice_rx_dist_hist.dat"))

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(12.6, 5.2), dpi=300, gridspec_kw={"width_ratios": [1.18, 1.0]}
    )
    fig.patch.set_facecolor("white")

    ax1.axvspan(200, 505, color="#FEF3C7", alpha=0.65, zorder=0, label=">200 km: Range limit & sparse traffic")
    ax1.bar(dists, counts, width=8.5, color="#0072B2", edgecolor="#0F172A", linewidth=0.35, zorder=2)
    ax1.set_yscale("log")
    ax1.set_yticks([1000, 10000, 100000])
    ax1.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{int(y):,}"))
    ax1.set_xlim(0, 505)
    ax1.set_ylim(200, 420000)
    ax1.axvline(200, color="#D55E00", ls="--", lw=1.4, zorder=3)
    ax1.grid(axis="y", ls=":", color="#CBD5E1", zorder=1)

    ax1.annotate(
        "0–10 km bin (5 km):\n176,910 pkts",
        xy=(5, 176910), xytext=(48, 228000),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=1.0),
        fontsize=7.8, fontweight="bold", color="#0F172A",
    )
    ax1.annotate(
        "85 km: 95,352 pkts",
        xy=(85, 95352), xytext=(112, 118000),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=1.0),
        fontsize=7.7, color="#0F172A",
    )
    # Keep 195->225 callout compact and place 275 km callout to the right so arrows never cross text
    ax1.annotate(
        "195 -> 225 km:\n8,658 -> 1,941 pkts",
        xy=(225, 1941), xytext=(204, 17500),
        arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.2),
        fontsize=7.5, fontweight="bold", color="#9A3412",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#D55E00", lw=0.9),
    )
    ax1.annotate(
        "275 km bump: 5,294 pkts\n(physical cause unstated\nin US Hydro 2011)",
        xy=(275, 5294), xytext=(335, 58000),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=1.0),
        fontsize=7.5, color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor="#94A3B8", lw=0.9),
    )

    ax1.set_title("A. 2010 Venice, LA NAIS Class A Range Distribution (Log Scale)",
                  fontsize=10.2, fontweight="bold", color="#0F172A", pad=8)
    ax1.set_xlabel("Distance from Venice, LA Receiver (10 km bins)", fontsize=9)
    ax1.set_ylabel("AIS Class A Packets Received (Log Scale)", fontsize=9)
    ax1.legend(loc="upper right", fontsize=7.6, frameon=True, facecolor="white", edgecolor="#CBD5E1")

    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_title("B. 2010 Offshore NAIS Horizon vs. 2026 Multi-Modal Ecosystem",
                  fontsize=10.2, fontweight="bold", color="#0F172A", pad=8)

    tiers = [
        (0.75, 0.21, "#EFF6FF", "#0072B2", "1. Documented Sensing Capabilities & Feeds in ERMA (2026)",
         "• USCG NAIS ship search (Guide v5.1; decoder & S-AIS mix unverified)\n"
         "• NESDIS Marine Pollution Surveillance Reports (MPSR)\n"
         "• Mobile SCAT/overflights via Esri Survey123, QuickCapture, & UAS/DIVER"),
        (0.50, 0.21, "#ECFDF5", "#009E73", "2. Parallel External Open Detection & Dark-Fleet Analytics",
         "• SkyTruth Cerulean: open AI + satellite oil-slick detection & potential sources\n"
         "• Global Fishing Watch: SAR + optical + AIS ML (dark vessels, offshore rigs)\n"
         "• EMSA CleanSeaNet (EU/EFTA); distinct from native ERMA API coupling"),
        (0.25, 0.21, "#FFF7ED", "#D55E00", "3. 2010 Baseline Sensing Limits (DWH Incident)",
         "• Offshore ships >200 km from shore NAIS receivers saw gaps up to 16 h\n"
         "• Manual SQL / PDF lookup & Find Me Spot; Good phones excluded; 24 h stale\n"
         "• Automated SAR+AIS attribution not documented in 2010–2011 DWH sources"),
        (0.03, 0.18, "#F8FAFC", "#475569", "4. Unfinished Protocol & Prevention Integration Gap",
         "• Cross-agency STAC/GeoJSON exchange between Cerulean/GFW & ERMA unverified\n"
         "• Automated kinematic/MMSI quality filtering & S-100/VDES remain open tasks"),
    ]
    for y, h, bg, ec, hdr, body in tiers:
        ax2.add_patch(FancyBboxPatch((0.02, y), 0.96, h, boxstyle="round,pad=0.012",
                                     facecolor=bg, edgecolor=ec, lw=1.4))
        ax2.text(0.04, y + h - 0.025, hdr, ha="left", va="top",
                 fontsize=8.4, fontweight="bold", color="#0F172A")
        ax2.text(0.04, y + h - 0.070, body, ha="left", va="top",
                 fontsize=7.3, linespacing=1.22, color="#1E293B")

    plt.tight_layout()
    out = Path("figures/fig-ais-evolution.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
