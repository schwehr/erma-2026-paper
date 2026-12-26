#!/usr/bin/env python3
"""Generate Figure 3: Architectural comparison (2010 vs 2026 ERMA) with evidence borders."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch


TIER_STYLE = {
    "observed": ("#0072B2", "solid", 1.9, "#EFF6FF"),
    "published": ("#009E73", "solid", 1.6, "#ECFDF5"),
    "unverified": ("#D55E00", "dashed", 1.7, "#FFF7ED"),
}


def draw_box(ax, x, y, w, h, title, body, tier):
    edge, ls, lw, face = TIER_STYLE[tier]
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.010,rounding_size=0.016",
        facecolor=face, edgecolor=edge, linestyle=ls, linewidth=lw, zorder=2,
    )
    ax.add_patch(patch)
    ax.text(x + 0.014, y + h - 0.014, title, ha="left", va="top",
            fontsize=9.1, fontweight="bold", color="#0F172A", zorder=3)
    ax.text(x + 0.014, y + h - 0.056, body, ha="left", va="top",
            fontsize=8.3, linespacing=1.18, color="#1E293B", zorder=3)


def main() -> None:
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.parse_math": False})
    fig, ax = plt.subplots(figsize=(9.2, 5.7), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    ax.add_patch(FancyBboxPatch((0.01, 0.14), 0.455, 0.78, boxstyle="round,pad=0.008",
                                facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.1, zorder=1))
    ax.text(0.237, 0.905, "2010 PHRI / DWH (UNH gomex2 & WOC Mirror)",
            ha="center", va="top", fontsize=9.4, fontweight="bold", color="#0F172A")

    ax.add_patch(FancyBboxPatch((0.530, 0.14), 0.460, 0.78, boxstyle="round,pad=0.008",
                                facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.1, zorder=1))
    ax.text(0.760, 0.905, "2026 Cloud SPA (erma.noaa.gov)",
            ha="center", va="top", fontsize=9.4, fontweight="bold", color="#0F172A")

    # Left stack
    draw_box(
        ax, 0.025, 0.68, 0.425, 0.16,
        "Client & Public Mirror",
        "• OpenLayers web map + Jul 2010 GeoDjango\n"
        "• NOAA WOC mirror launched Jun 10, 2010\n"
        "• Find Me Spot NRDA; external Simile timeline",
        "published",
    )
    draw_box(
        ax, 0.025, 0.48, 0.425, 0.155,
        "Coupled App & GIS Stack",
        "• MapServer + FeatureServer + PostGIS\n"
        "• UNH RCC host infrastructure + Nagios\n"
        "• ACP/ESI layers + nowCOAST 30 WMS layers",
        "published",
    )
    draw_box(
        ax, 0.025, 0.28, 0.425, 0.155,
        "AIS Ingestion & Filtering",
        "• NAIS (>4 GB/d raw → ~1 GB/d filtered)\n"
        "• noaadata decoder → libais (May 21)\n"
        "• Jun 11/14 2-min responder public feed",
        "published",
    )
    draw_box(
        ax, 0.025, 0.155, 0.425, 0.09,
        "2010 Archive Scope",
        "Documented in US Hydro 2011 & CCOM 2010.",
        "published",
    )

    # Right stack
    draw_box(
        ax, 0.545, 0.68, 0.430, 0.16,
        "Observed Client Config (8 Portals)",
        "• Angular 21.2.5 SPA + OpenLayers (ol/proj)\n"
        "• 8 regional portals; RBAC: admin.site &\n"
        "  arcgis_server_authentication",
        "observed",
    )
    draw_box(
        ax, 0.545, 0.48, 0.430, 0.155,
        "Observed API Endpoint Config",
        "• REST: prod-erma-api & prod-esi-api\n"
        "• WebSocket: prod-erma-api.orr.noaa.gov/ws\n"
        "• Static SPA served apart from API host",
        "observed",
    )
    draw_box(
        ax, 0.545, 0.28, 0.430, 0.155,
        "Documented Cloud & 5.5–5.7 Features",
        "• Oct 2019 split; FISMA AWS (Guide v5.1)\n"
        "• DIVER, ResponseLink, NESDIS; Standalone\n"
        "• Dashboards, 5.5 copy, 5.7 Esri Carousel",
        "published",
    )
    draw_box(
        ax, 0.545, 0.155, 0.430, 0.09,
        "Unlocated Core Code [Unverified / Non-Public]",
        "0 ERMA UI/API repos in sampled orgs; SLAs gap.",
        "unverified",
    )

    # Clean non-piercing arrows in gaps (padding=0.010 -> gap is 0.635..0.680 -> arrow 0.648..0.668)
    for x_mid in (0.237, 0.760):
        for y0, y1 in [(0.448, 0.468), (0.648, 0.668)]:
            ax.annotate("", xy=(x_mid, y1), xytext=(x_mid, y0),
                        arrowprops=dict(arrowstyle="->", color="#475569", lw=1.4), zorder=5)

    ax.annotate("", xy=(0.525, 0.55), xytext=(0.470, 0.55),
                arrowprops=dict(arrowstyle="->,head_width=0.35,head_length=0.4", color="#0F172A", lw=1.9))
    ax.text(0.497, 0.580, "2019\nSplit", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color="#0F172A")

    handles = [
        mpatches.Patch(facecolor="#EFF6FF", edgecolor="#0072B2", lw=1.8, label="[Observed-Live 2026-12]"),
        mpatches.Patch(facecolor="#ECFDF5", edgecolor="#009E73", lw=1.6, label="[Federal / Agency-Published; Author-Archive]"),
        mpatches.Patch(facecolor="#FFF7ED", edgecolor="#D55E00", lw=1.7, ls="--", label="[Unverified / Non-Public]"),
    ]
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.012), ncol=3,
              frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=8.3)

    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(0, 0.98)
    ax.axis("off")
    ax.set_title("ERMA Architectural Evolution (2010–2026) With Evidence Boundaries",
                 fontsize=11.4, fontweight="bold", color="#0F172A", pad=8)

    plt.tight_layout()
    out = Path("figures/fig-arch-evolution.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
