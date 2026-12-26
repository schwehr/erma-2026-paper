#!/usr/bin/env python3
"""Generate Figure 5: Illustrative Value-of-Information (VoI) breakeven sensitivity surface."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.patches import FancyBboxPatch


def main() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 9.0,
        "text.parse_math": False,
    })

    c_addr = np.linspace(50.0, 1000.0, 300)
    c_erma = np.linspace(1.0, 25.0, 300)
    X, Y = np.meshgrid(c_addr, c_erma)
    Z = (Y / X) * 100.0

    fig, (ax, ax_note) = plt.subplots(
        1, 2, figsize=(9.4, 4.8), dpi=300, gridspec_kw={"width_ratios": [1.08, 1.04]}
    )
    fig.patch.set_facecolor("white")

    im = ax.pcolormesh(X, Y, Z, shading="auto", cmap="cividis_r", vmin=0.0, vmax=20.0)
    cbar = fig.colorbar(im, ax=ax, pad=0.025, extend="max")
    cbar.set_label("Breakeven Gain (% of Base; top ≥20%, ≤50%)", fontsize=8.4)

    low_levels = [0.5, 1.0, 2.0, 5.0]
    cs_low = ax.contour(X, Y, Z, levels=low_levels, colors="#0F172A", linewidths=1.3, linestyles="-")
    lbls_low = ax.clabel(cs_low, fmt="%.1f%%", inline=True, fontsize=8.6, colors="#0F172A",
                         manual=[(840, 4.2), (830, 8.3), (750, 15.0), (420, 21.0)])
    for t in lbls_low:
        t.set_fontweight("bold")
        t.set_path_effects([pe.withStroke(linewidth=2.0, foreground="white")])

    high_levels = [10.0, 15.0, 20.0]
    cs_hi = ax.contour(X, Y, Z, levels=high_levels, colors="white", linewidths=1.25, linestyles="-")
    lbls_hi = ax.clabel(cs_hi, fmt="%.1f%%", inline=True, fontsize=8.4, colors="white",
                        manual=[(212, 21.2), (138, 20.8), (72, 14.5)])
    for t in lbls_hi:
        t.set_fontweight("bold")
        t.set_path_effects([pe.withStroke(linewidth=2.0, foreground="#0F172A")])

    ax.axhspan(3.0, 10.0, facecolor="none", edgecolor="#D55E00", lw=1.6, ls="--")
    ax.scatter([500.0, 500.0], [3.0, 10.0], s=48, color="#D55E00", edgecolor="white", linewidth=1.1, zorder=5)
    ax.annotate(
        "$3M–$10M/yr O&M Band\n(At $500M base: 0.6–2.0%)",
        xy=(500.0, 10.0), xytext=(690, 19.6),
        ha="center", va="center", fontsize=8.2, fontweight="bold", color="#FFFFFF",
        arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.6),
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#0F172A", alpha=0.88, edgecolor="#D55E00", lw=1.2),
    )

    ax.set_xlabel("Hypothetical Annual Addressable Base ($M/yr)", fontsize=8.8)
    ax.set_ylabel("Hypothetical ERMA O&M Budget ($M/yr)", fontsize=8.8)
    ax.set_title("A. Illustrative VoI Breakeven (BCR = 1)", fontsize=10.2, fontweight="bold", color="#0F172A", pad=7)

    ax_note.axis("off")
    ax_note.set_xlim(0, 1)
    ax_note.set_ylim(0, 1)
    ax_note.set_title("B. Empirical Context vs. Budget Gap", fontsize=10.2, fontweight="bold", color="#0F172A", pad=7)

    notes = [
        (0.71, 0.25, "#FFF7ED", "#D55E00",
         "Budget Disclosure Gap [Unverified / Non-Public]",
         "• Public OR&R/IAA pages do not isolate ERMA spend.\n"
         "• Left surface is parametric sensitivity only (no ROI fit)."),
        (0.39, 0.28, "#EFF6FF", "#0072B2",
         "Observed Cost, Settlement & OSLTF Scales",
         "• DWH: BP spill cost ~$16B (US Hydro 2011); NRDA ≤$8.8B\n"
         "• DARRP 30-yr (incl. Superfund & DWH overlap): $10.7B\n"
         "• 2018 SONS: OSLTF ~$6B; $170M (+$100M) cap (legal transfers)"),
        (0.03, 0.32, "#ECFDF5", "#009E73",
         "Federal Geospatial BCA (3D Nation App. K)",
         "• Uniform QL/UF: $9.99B/yr vs $3.35B/yr (BCR 2.98/2.94)\n"
         "• Order 1a (100-yr): $163.8M/yr vs $70.4M/yr (BCR 2.33/1.48)\n"
         "• UxS Order 2 (>100 m): BCR 1.62–24.35"),
    ]
    for y, h, bg, ec, hdr, body in notes:
        ax_note.add_patch(FancyBboxPatch((0.02, y), 0.96, h, boxstyle="round,pad=0.010",
                                         facecolor=bg, edgecolor=ec, lw=1.4))
        ax_note.text(0.04, y + h - 0.016, hdr, ha="left", va="top",
                     fontsize=8.8, fontweight="bold", color="#0F172A")
        ax_note.text(0.04, y + h - 0.062, body, ha="left", va="top",
                     fontsize=7.4, linespacing=1.18, color="#1E293B")

    fig.suptitle(
        "Illustrative Value-of-Information Breakeven Surface (ERMA Budgets Undisclosed)",
        fontsize=11.0, fontweight="bold", color="#0F172A", y=0.98
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    out = Path("figures/fig-econ-breakeven.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
