#!/usr/bin/env python3
"""Generate Figure 1: Institutional and technical ERMA timeline (1976-2026)."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


COLORS = {
    "catalyst": "#D55E00",
    "institution": "#0072B2",
    "tech": "#009E73",
    "modern": "#CC79A7",
}


def main() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.5,
        "text.parse_math": False,
    })

    fig, ax = plt.subplots(figsize=(14.0, 6.4), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Alternating stem tiers (+1.0 / +2.15 above, -1.0 / -2.15 below) eliminate horizontal box overlap
    milestones = [
        (0.7, +1, 1.05, "catalyst", "Dec 1976", "Argo Merchant spill\n(7.7M gal; SOR liaison)"),
        (1.6, -1, 1.05, "tech", "1979", "OSSM model & ESI\nmaps (post-Ixtoc 1)"),
        (2.6, +1, 2.05, "catalyst", "Mar 1989 / 1990", "Exxon Valdez & OPA 90\n(SONS, OSLTF, NRDA)"),
        (3.5, -1, 2.05, "institution", "1999", "NOAA OR&R formed;\nGNOME trajectory suite"),
        (4.6, +1, 1.05, "institution", "2006–2007", "PHRI UNH workshop &\nPortsmouth demo"),
        (5.6, -1, 1.05, "tech", "2006–2009", "SR-162 AIS, nowCOAST,\nUNH RCC & Caribbean"),
        (6.7, +1, 2.05, "catalyst", "Apr–Jun 2010", "Deepwater Horizon COP;\nGeoPlatform & Allen mandate"),
        (7.7, -1, 2.05, "tech", "May–Jul 2010", "libais cutover (May 21)\n& GeoDjango UI (Jul)"),
        (8.8, +1, 1.05, "institution", "2012–2013", "Sandy Photologger & BSEE\nStandalone ERMA"),
        (9.8, -1, 1.05, "institution", "2018", "USCG ALCOAST 120/18\n& SONS Exec Seminar"),
        (10.8, +1, 2.05, "modern", "Oct 2019", "Decoupled UI/API rewrite;\nDIVER/NESDIS & Dashboards"),
        (11.8, -1, 2.05, "modern", "2023–2024", "AWS Guide v5.1, USCG IAA\n& SHARE IT Act (PL 118-187)"),
        (12.8, +1, 1.05, "modern", "2025–2026", "Angular 21.2.5 SPA:\nERMA 5.5, 5.6 & 5.7"),
    ]

    ax.axvspan(0.0, 4.05, color="#F1F5F9", alpha=0.85, zorder=0)
    ax.axvspan(4.05, 8.25, color="#EFF6FF", alpha=0.85, zorder=0)
    ax.axvspan(8.25, 13.6, color="#F8FAFC", alpha=0.85, zorder=0)

    ax.axvline(4.05, color="#94A3B8", ls="--", lw=1.0, zorder=1)
    ax.axvline(8.25, color="#94A3B8", ls="--", lw=1.0, zorder=1)

    ax.text(2.02, 3.02, "Era I: Foundational Doctrine\n(1976–2005)", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color="#334155")
    ax.text(6.15, 3.02, "Era II: PHRI & Deepwater Horizon\n(2006–2011)", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color="#1E3A8A")
    ax.text(10.92, 3.02, "Era III: Operationalization & Cloud SPA\n(2012–2026)", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color="#334155")

    ax.plot([0.2, 13.4], [0, 0], color="#1E293B", lw=2.4, zorder=2)

    for x, sign, height, cat, yr, desc in milestones:
        c = COLORS[cat]
        y_tip = sign * height
        ax.plot([x, x], [0, y_tip], color=c, lw=1.5, zorder=3)
        ax.scatter([x], [0], s=60, color=c, edgecolor="white", linewidth=1.2, zorder=4)
        va = "bottom" if sign > 0 else "top"
        y_text = y_tip + sign * 0.08
        label = f"{yr}\n{desc}"
        ax.text(
            x,
            y_text,
            label,
            ha="center",
            va=va,
            fontsize=7.7,
            linespacing=1.18,
            color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.28", facecolor="white", edgecolor=c, lw=1.1),
            zorder=5,
        )

    ax.set_xlim(0.0, 13.6)
    ax.set_ylim(-2.95, 3.30)
    ax.axis("off")

    legend_handles = [
        mpatches.Patch(color=COLORS["catalyst"], label="Major Incident / Statutory Catalyst"),
        mpatches.Patch(color=COLORS["institution"], label="NOAA / USCG / UNH Institutional Governance"),
        mpatches.Patch(color=COLORS["tech"], label="Open-Source / AIS / Trajectory Software"),
        mpatches.Patch(color=COLORS["modern"], label="Decoupled Architecture & 2019–2026 Cloud Releases"),
    ]
    ax.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.02),
        ncol=4,
        frameon=True,
        facecolor="white",
        edgecolor="#CBD5E1",
        fontsize=8.2,
    )

    ax.set_title(
        "Fifty Years from Argo Merchant (1976) to Cloud-Hosted ERMA 5.7 (2026)",
        fontsize=12.4,
        fontweight="bold",
        color="#0F172A",
        pad=10,
    )
    fig.text(
        0.5,
        0.012,
        "Piecewise milestone spacing across three eras. Sources: NOAA OR&R archives, UNH CCOM reports (2007–2011), US Hydro 2011, and USCG/NOAA 2018–2026 releases.",
        ha="center",
        fontsize=7.8,
        color="#475569",
    )

    plt.tight_layout(rect=[0.01, 0.08, 0.99, 0.97])
    out = Path("figures/fig-timeline.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
