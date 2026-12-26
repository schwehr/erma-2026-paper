#!/usr/bin/env python3
"""Generate Figure 2: Architectural comparison (2010 vs 2026 ERMA) with evidence borders."""

from __future__ import annotations

from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch


TIER_STYLE = {
    "observed": ("#0072B2", "solid", 2.0, "#EFF6FF"),
    "published": ("#009E73", "solid", 1.7, "#ECFDF5"),
    "unverified": ("#D55E00", "dashed", 1.8, "#FFF7ED"),
}


def draw_box(ax, x, y, w, h, title, body, tier):
    edge, ls, lw, face = TIER_STYLE[tier]
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.012,rounding_size=0.018",
        facecolor=face,
        edgecolor=edge,
        linestyle=ls,
        linewidth=lw,
        zorder=2,
    )
    ax.add_patch(patch)
    ax.text(
        x + 0.015,
        y + h - 0.020,
        title,
        ha="left",
        va="top",
        fontsize=8.6,
        fontweight="bold",
        color="#0F172A",
        zorder=3,
    )
    ax.text(
        x + 0.015,
        y + h - 0.062,
        body,
        ha="left",
        va="top",
        fontsize=7.35,
        linespacing=1.22,
        color="#1E293B",
        zorder=3,
    )


def main() -> None:
    plt.rcParams.update({"font.family": "DejaVu Sans", "text.parse_math": False})
    fig, ax = plt.subplots(figsize=(13.6, 7.0), dpi=300)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    ax.add_patch(FancyBboxPatch((0.015, 0.13), 0.455, 0.79, boxstyle="round,pad=0.008",
                                facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.2, zorder=1))
    ax.text(0.242, 0.900, "2010 PHRI / DWH Baseline (UNH gomex2 & WOC Mirror)",
            ha="center", va="top", fontsize=9.5, fontweight="bold", color="#0F172A")

    ax.add_patch(FancyBboxPatch((0.525, 0.13), 0.460, 0.79, boxstyle="round,pad=0.008",
                                facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.2, zorder=1))
    ax.text(0.755, 0.900, "2026 Cloud SPA Architecture (erma.noaa.gov)",
            ha="center", va="top", fontsize=9.8, fontweight="bold", color="#0F172A")

    # Left stack
    draw_box(
        ax, 0.035, 0.68, 0.415, 0.16,
        "Client & Public Mirror",
        "• OpenLayers 2.x web map + GeoDjango admin (Jul 2010)\n"
        "• NOAA WOC GeoPlatform mirror launched Jun 10, 2010\n"
        "• Integrated Find Me Spot NRDA; separate Simile timeline",
        "published",
    )
    draw_box(
        ax, 0.035, 0.49, 0.415, 0.15,
        "Coupled App & GIS Stack",
        "• MapServer + FeatureServer + PostgreSQL/PostGIS\n"
        "• Tight UI/server coupling on UNH RCC hosts + Nagios\n"
        "• Static ACP/ESI layers + nowCOAST 30 dynamic WMS",
        "published",
    )
    draw_box(
        ax, 0.035, 0.29, 0.415, 0.16,
        "AIS Ingestion & Filtering",
        "• USCG NAIS feed (>4 GB/day raw -> ~1 GB/day filtered)\n"
        "• Research noaadata decoder -> libais cutover (May 21)\n"
        "• Jun 11/14 mandate: 2-min response-vessel public feed",
        "published",
    )
    draw_box(
        ax, 0.035, 0.15, 0.415, 0.105,
        "Operational Evidence Boundary (2010)",
        "Source code & host architecture directly documented in\n"
        "US Hydro 2011 (ushydro.tex) and CCOM 2010 report.",
        "published",
    )

    # Right stack
    draw_box(
        ax, 0.545, 0.68, 0.420, 0.16,
        "Observed Live SPA Bundle (8 Portals)",
        "• Angular 21.2.5 SPA + OpenLayers (ol/proj) client bundle\n"
        "• 8 regional portals served on shared web client\n"
        "• RBAC flags (admin.site, arcgis_server_authentication)",
        "observed",
    )
    draw_box(
        ax, 0.545, 0.50, 0.420, 0.14,
        "Publicly Observed API & GIS Edge",
        "• Decoupled REST: prod-erma-api & prod-esi-api endpoints\n"
        "• Realtime WebSocket: wss://prod-erma-api.orr.noaa.gov/ws\n"
        "• Static SPA assets served independently of prod-erma-api",
        "observed",
    )
    draw_box(
        ax, 0.545, 0.32, 0.420, 0.14,
        "Documented Cloud Stack & Release Features",
        "• Oct 2019 UI/API split; FISMA AWS + PostGIS (Guide v5.1, May 2023)\n"
        "• API pushes: DIVER, ResponseLink, NESDIS; Standalone ERMA\n"
        "• Dashboards, graticules, 5.5 table-copy, 5.7 Photo Carousel",
        "published",
    )
    draw_box(
        ax, 0.545, 0.15, 0.420, 0.135,
        "Non-Public Internal Core [Unverified / Non-Public]",
        "• 0 ERMA UI/API repos in sampled public GitHub orgs\n"
        "• Internal backend runtime, DB schema, & AWS orchestration\n"
        "  unavailable; p99 latency & uptime SLAs undisclosed",
        "unverified",
    )

    for x_mid, ys in [(0.242, [(0.472, 0.478), (0.652, 0.668)]), (0.755, [(0.472, 0.488), (0.652, 0.668)])]:
        for y0, y1 in ys:
            ax.annotate("", xy=(x_mid, y1), xytext=(x_mid, y0),
                        arrowprops=dict(arrowstyle="->", color="#475569", lw=1.4), zorder=5)

    ax.annotate("", xy=(0.520, 0.56), xytext=(0.474, 0.56),
                arrowprops=dict(arrowstyle="->,head_width=0.35,head_length=0.4", color="#0F172A", lw=2.0))
    ax.text(0.497, 0.585, "2019\nSplit", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color="#0F172A")

    handles = [
        mpatches.Patch(facecolor="#EFF6FF", edgecolor="#0072B2", lw=2.0,
                       label="[Observed-Live 2026-12]: Live SPA bundle & API endpoints"),
        mpatches.Patch(facecolor="#ECFDF5", edgecolor="#009E73", lw=1.7,
                       label="[NOAA-Published / Author-Archive]: Docs, blogs & guides"),
        mpatches.Patch(facecolor="#FFF7ED", edgecolor="#D55E00", lw=1.8, ls="--",
                       label="[Unverified / Non-Public]: Core code & SLAs undisclosed"),
    ]
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 0.015), ncol=3,
              frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=8.0)

    ax.set_xlim(-0.01, 1.01)
    ax.set_ylim(0, 0.98)
    ax.axis("off")
    ax.set_title(
        "ERMA Architectural Evolution (2010–2026) With Explicit Evidence-Tier Boundaries",
        fontsize=12.4,
        fontweight="bold",
        color="#0F172A",
        pad=8,
    )

    plt.tight_layout()
    out = Path("figures/fig-arch-evolution.png")
    fig.savefig(out, dpi=300)
    plt.close(fig)
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
