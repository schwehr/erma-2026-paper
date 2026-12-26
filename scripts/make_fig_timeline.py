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
        "font.size": 9.0,
        "text.parse_math": False,
    })

    # Target ~9.2 in design width so 8.8-9.2 pt labels print >= 6.8-7.1 pt at 7.06 in page width
    fig, ax = plt.subplots(figsize=(9.2, 4.9), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    milestones = [
        (0.75, +1, 0.95, "catalyst", "Dec 1976", "Argo Merchant\n(7.7M gal; SOR)"),
        (1.65, -1, 0.95, "tech", "1979", "OSSM & ESI\n(post-Ixtoc 1)"),
        (2.48, +1, 1.98, "catalyst", "1989 / 1990", "Exxon Valdez & OPA 90\n(OSLTF, NRDA, SONS)"),
        (3.15, -1, 1.98, "institution", "1999", "NOAA OR&R formed;\nGNOME suite"),
        (4.60, +1, 0.95, "institution", "2006–2007", "UNH PHRI &\nPortsmouth demo"),
        (5.60, -1, 0.95, "tech", "2006–2009", "SR-162 AIS, RCC\n& Caribbean"),
        (6.65, +1, 1.98, "catalyst", "Apr–Jun 2010", "Deepwater Horizon;\nWOC & Allen mandate"),
        (7.28, -1, 1.98, "tech", "May–Jul 2010", "libais cutover\n& GeoDjango UI"),
        (8.75, +1, 0.95, "institution", "2012–2013", "Sandy photos &\nStandalone ERMA"),
        (9.75, -1, 0.95, "institution", "2018", "ALCOAST 120/18\n& SONS AAR"),
        (10.75, +1, 1.98, "modern", "Oct 2019", "UI/API split;\nDIVER & Dashboards"),
        (11.75, -1, 1.98, "modern", "2023–2024", "AWS v5.1, IAA\n& SHARE IT Act"),
        (12.75, +1, 0.95, "modern", "2025–2026", "Angular 21.2.5;\nERMA 5.5–5.7"),
    ]

    ax.axvspan(0.0, 4.00, color="#F1F5F9", alpha=0.85, zorder=0)
    ax.axvspan(4.00, 8.20, color="#EFF6FF", alpha=0.85, zorder=0)
    ax.axvspan(8.20, 13.55, color="#F8FAFC", alpha=0.85, zorder=0)

    ax.axvline(4.00, color="#94A3B8", ls="--", lw=1.0, zorder=1)
    ax.axvline(8.20, color="#94A3B8", ls="--", lw=1.0, zorder=1)

    ax.text(2.00, 3.20, "Era I: Doctrine\n(1976–2005)", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#334155")
    ax.text(6.10, 3.20, "Era II: PHRI & DWH\n(2006–2011)", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#1E3A8A")
    ax.text(10.88, 3.20, "Era III: Operational Scale &\nCloud SPA (2012–2026)", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color="#334155")

    ax.plot([0.2, 13.35], [0, 0], color="#1E293B", lw=2.2, zorder=2)

    for x, sign, height, cat, yr, desc in milestones:
        c = COLORS[cat]
        y_tip = sign * height
        ax.plot([x, x], [0, y_tip], color=c, lw=1.4, zorder=3)
        ax.scatter([x], [0], s=55, color=c, edgecolor="white", linewidth=1.1, zorder=4)
        va = "bottom" if sign > 0 else "top"
        y_text = y_tip + sign * 0.08
        ax.text(
            x, y_text, f"{yr}\n{desc}",
            ha="center", va=va, fontsize=8.4, linespacing=1.15, color="#0F172A",
            bbox=dict(boxstyle="round,pad=0.26", facecolor="white", edgecolor=c, lw=1.1),
            zorder=5,
        )

    ax.set_xlim(0.0, 13.55)
    ax.set_ylim(-2.82, 3.55)
    ax.axis("off")

    legend_handles = [
        mpatches.Patch(color=COLORS["catalyst"], label="Incident / Statute"),
        mpatches.Patch(color=COLORS["institution"], label="NOAA / USCG / UNH"),
        mpatches.Patch(color=COLORS["tech"], label="AIS / Open Software"),
        mpatches.Patch(color=COLORS["modern"], label="2019–2026 Cloud & API"),
    ]
    ax.legend(
        handles=legend_handles, loc="upper center", bbox_to_anchor=(0.5, -0.02),
        ncol=4, frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=8.6,
    )
    ax.set_title(
        "Fifty Years from Argo Merchant (1976) to Cloud-Hosted ERMA 5.7 (2026)",
        fontsize=11.4, fontweight="bold", color="#0F172A", pad=8,
    )
    fig.text(
        0.5, 0.012,
        "Piecewise milestone spacing across three eras. Sources: NOAA OR&R, UNH CCOM, US Hydro 2011, and USCG.",
        ha="center", fontsize=8.2, color="#475569",
    )

    plt.tight_layout(rect=[0.01, 0.055, 0.99, 0.97])
    out = Path("figures/fig-timeline.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
