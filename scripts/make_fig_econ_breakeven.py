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
        "font.size": 8.8,
        "text.parse_math": False,  # Preserve literal $ signs cleanly
    })

    c_addr = np.linspace(50.0, 1000.0, 300)
    c_erma = np.linspace(1.0, 25.0, 300)
    X, Y = np.meshgrid(c_addr, c_erma)
    Z = (Y / X) * 100.0

    fig, (ax, ax_note) = plt.subplots(
        1, 2, figsize=(12.2, 5.3), dpi=300, gridspec_kw={"width_ratios": [1.35, 1.0]}
    )
    fig.patch.set_facecolor("white")

    im = ax.pcolormesh(X, Y, Z, shading="auto", cmap="cividis_r", vmin=0.0, vmax=20.0)
    cbar = fig.colorbar(im, ax=ax, pad=0.025, extend="max")
    cbar.set_label("Breakeven Efficiency Gain (% of Base; top >=20%, up to 50%)", fontsize=8.3)

    # Dark crisp lines & labels on the pale/tan region; white with dark halo everywhere so print-legible
    low_levels = [0.5, 1.0, 2.0, 5.0]
    cs_low = ax.contour(X, Y, Z, levels=low_levels, colors="#0F172A", linewidths=1.35, linestyles="-")
    lbls_low = ax.clabel(cs_low, fmt="%.1f%%", inline=True, fontsize=8.2, colors="#0F172A",
                         manual=[(840, 4.2), (830, 8.3), (750, 15.0), (420, 21.0)])
    for t in lbls_low:
        t.set_fontweight("bold")
        t.set_path_effects([pe.withStroke(linewidth=2.0, foreground="white")])

    high_levels = [10.0, 15.0, 20.0]
    cs_hi = ax.contour(X, Y, Z, levels=high_levels, colors="white", linewidths=1.25, linestyles="-")
    lbls_hi = ax.clabel(cs_hi, fmt="%.1f%%", inline=True, fontsize=8.0, colors="white",
                        manual=[(215, 21.5), (140, 21.0), (105, 21.0)])
    for t in lbls_hi:
        t.set_fontweight("bold")
        t.set_path_effects([pe.withStroke(linewidth=2.0, foreground="#0F172A")])

    ax.axhspan(3.0, 10.0, facecolor="none", edgecolor="#D55E00", lw=1.6, ls="--")
    ax.scatter([500.0, 500.0], [3.0, 10.0], s=48, color="#D55E00", edgecolor="white", linewidth=1.1, zorder=5)
    ax.annotate(
        "Hypothetical $3M–$10M/yr O&M Band\n(At $500M base, breakeven = 0.6–2.0%)",
        xy=(500.0, 10.0), xytext=(695, 19.8),
        ha="center", va="center", fontsize=7.8, fontweight="bold", color="#FFFFFF",
        arrowprops=dict(arrowstyle="->", color="#D55E00", lw=1.6),
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#0F172A", alpha=0.88, edgecolor="#D55E00", lw=1.2),
    )

    ax.set_xlabel("Hypothetical Annual Addressable Response & Coordination Cost Base ($M/yr)", fontsize=8.8)
    ax.set_ylabel("Hypothetical ERMA Platform O&M Budget ($M/yr)", fontsize=8.8)
    ax.set_title("A. Illustrative VoI Breakeven Sensitivity Surface (BCR = 1)",
                 fontsize=10.0, fontweight="bold", color="#0F172A", pad=8)

    ax_note.axis("off")
    ax_note.set_xlim(0, 1)
    ax_note.set_ylim(0, 1)
    ax_note.set_title("B. Empirical Financial Anchors vs. Disclosed Data Gap",
                      fontsize=10.0, fontweight="bold", color="#0F172A", pad=8)

    notes = [
        (0.71, 0.25, "#FFF7ED", "#D55E00",
         "Explicit Budget Gap [Unverified / Non-Public]",
         "• Public OR&R About, IAA, and FY20–23 pages do NOT isolate\n"
         "  annual ERMA engineering or AWS spend from OR&R totals.\n"
         "• Surface on left is parametric sensitivity only (zero fitted ROI)."),
        (0.40, 0.27, "#EFF6FF", "#0072B2",
         "Verified Response, Settlement & OSLTF Scales",
         "• DWH scales: BP spill cost est. ~$16B (US Hydro 2011); NRDA up to $8.8B\n"
         "• DARRP 30-yr recovery thru FY23: $10.7B (incl. Superfund & DWH overlap)\n"
         "• 2018 SONS AAR: OSLTF ~$6B balance; $170M (+$100M) emergency cap\n"
         "  [Note: NRDA awards are legal transfers, not direct welfare surpluses]"),
        (0.04, 0.32, "#ECFDF5", "#009E73",
         "Federal Geospatial BCA Comparator (3D Nation App. K)",
         "• Inland QL0HD Annual topo: $9.99B/yr benefit vs $3.35B/yr cost\n"
         "• Status-quo Order 1a (100-yr cadence): $163.8M/yr vs $70.4M/yr\n"
         "  (BCR 2.33 full / 1.48 reduced); UxS Order 2 >100m: BCR 1.62–24.35\n"
         "• Illustrates formal federal spatial BCA discipline for ERMA."),
    ]
    for y, h, bg, ec, hdr, body in notes:
        ax_note.add_patch(FancyBboxPatch((0.02, y), 0.96, h, boxstyle="round,pad=0.012",
                                         facecolor=bg, edgecolor=ec, lw=1.4))
        ax_note.text(0.04, y + h - 0.022, hdr, ha="left", va="top",
                     fontsize=8.2, fontweight="bold", color="#0F172A")
        ax_note.text(0.04, y + h - 0.068, body, ha="left", va="top",
                     fontsize=7.3, linespacing=1.22, color="#1E293B")

    fig.suptitle(
        "Illustrative Value-of-Information (VoI) Breakeven Sensitivity Surface (ERMA Lifecycle Budgets Undisclosed)",
        fontsize=11.4, fontweight="bold", color="#0F172A", y=0.98
    )
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    out = Path("figures/fig-econ-breakeven.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
