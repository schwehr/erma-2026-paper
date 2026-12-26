#!/usr/bin/env python3
"""Generate Figure 2: 2010 Venice LA NAIS histogram and 2026 sensing ecosystem."""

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
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9.0, "text.parse_math": False})

    dists, counts = load_histogram(Path("data/venice_rx_dist_hist.dat"))

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(9.4, 4.7), dpi=300, gridspec_kw={"width_ratios": [1.08, 1.0]}
    )
    fig.patch.set_facecolor("white")

    ax1.axvspan(200, 505, color="#FEF3C7", alpha=0.65, zorder=0, label=">200 km offshore limit")
    ax1.bar(dists, counts, width=8.5, color="#0072B2", edgecolor="#0F172A", linewidth=0.35, zorder=2)
    ax1.set_yscale("log")
    ax1.set_yticks([1000, 10000, 100000])
    ax1.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{int(y):,}"))
    ax1.set_xlim(0, 505)
    ax1.set_ylim(200, 440000)
    ax1.axvline(200, color="#D55E00", ls="--", lw=1.4, zorder=3)
    ax1.grid(axis="y", ls=":", color="#CBD5E1", zorder=1)

    ax1.annotate(
        "0–10 km bin (5 km):\n176,910 pkts",
        xy=(5, 176910), xytext=(24, 245000),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=1.0),
        fontsize=8.3, fontweight="bold", color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none", alpha=0.92),
        zorder=6,
    )
    ax1.annotate(
        "85 km:\n95,352 pkts",
        xy=(85, 95352), xytext=(98, 118000),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=1.0),
        fontsize=8.2, color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="none", alpha=0.92),
        zorder=6,
    )
    ax1.annotate(
        "195 → 225 km:\n8,658 → 1,941",
        xy=(225, 1941), xytext=(204, 18500),
        arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.2),
        fontsize=8.2, fontweight="bold", color="#9A3412",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#D55E00", lw=0.9),
    )
    ax1.annotate(
        "275 km: 5,294 pkts\n(mechanism unstated)",
        xy=(275, 5294), xytext=(330, 62000),
        arrowprops=dict(arrowstyle="->", color="#0F172A", lw=1.0),
        fontsize=8.1, color="#0F172A",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#94A3B8", lw=0.9),
    )

    ax1.set_title("A. 2010 Venice NAIS Histogram (Log Scale)", fontsize=10.2, fontweight="bold", color="#0F172A", pad=7)
    ax1.set_xlabel("Distance from Venice Receiver (10 km bins)", fontsize=9.0)
    ax1.set_ylabel("AIS Class A Packets (Log Scale)", fontsize=9.0)
    ax1.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white", edgecolor="#CBD5E1")

    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_title("B. 2010 Horizon vs. 2026 Sensing Layers", fontsize=10.2, fontweight="bold", color="#0F172A", pad=7)

    tiers = [
        (0.76, 0.20, "#EFF6FF", "#0072B2", "1. Documented ERMA Capabilities (2026)",
         "• USCG NAIS ship search (decoder unverified)\n"
         "• NESDIS Marine Pollution Surveillance (MPSR)\n"
         "• Survey123, QuickCapture, & UAS via DIVER"),
        (0.515, 0.20, "#ECFDF5", "#009E73", "2. Parallel External Analytics Platforms",
         "• SkyTruth Cerulean: AI satellite slick detection\n"
         "• Global Fishing Watch: dark-vessel ML summaries\n"
         "• EMSA CleanSeaNet (EU/EFTA SAR + AIS)"),
        (0.27, 0.20, "#FFF7ED", "#D55E00", "3. 2010 Baseline Sensing Limits (DWH)",
         "• Ships >200 km from shore NAIS: ≤16 h gaps\n"
         "• Manual SQL/PDF lists; Good phones excluded\n"
         "• Automated SAR+AIS not in 2010–11 sources"),
        (0.025, 0.20, "#F8FAFC", "#475569", "4. Unfinished Integration & Standards Gap",
         "• STAC/GeoJSON Cerulean/GFW exchange unverified\n"
         "• Open AIS kinematic QA & S-100/VDES open"),
    ]
    for y, h, bg, ec, hdr, body in tiers:
        ax2.add_patch(FancyBboxPatch((0.02, y), 0.96, h, boxstyle="round,pad=0.010",
                                     facecolor=bg, edgecolor=ec, lw=1.4))
        ax2.text(0.04, y + h - 0.015, hdr, ha="left", va="top",
                 fontsize=8.9, fontweight="bold", color="#0F172A")
        ax2.text(0.04, y + h - 0.062, body, ha="left", va="top",
                 fontsize=8.2, linespacing=1.18, color="#1E293B")

    plt.tight_layout()
    out = Path("figures/fig-ais-evolution.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
