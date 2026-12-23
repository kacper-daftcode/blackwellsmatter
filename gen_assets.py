#!/usr/bin/env python3
"""
Generate dark-mode obsidian 300-DPI figures + high-resolution halftone dot-matrix
Blackwell GB202 silicon art for blackwellsmatter.com!
"""
import math, os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = "/workspace/blackwellsmatter/assets/figs"
os.makedirs(OUT, exist_ok=True)

# Obsidian cyberpunk hardware-lab palette (matching 0xSero aesthetic!)
BG      = "#0E0E11"
PANEL   = "#141418"
GRID    = "#22222A"
EDGE    = "#2D2D38"
INK     = "#F2F2F5"
MUTED   = "#8E8E9A"
DIM     = "#5A5A66"
RC_C    = "#52525E"
S9_C    = "#3B82F6"
S10_C   = "#0EA5E9"
EM_C    = "#10B981"
EM_HI   = "#34D399"
CORAL   = "#EF4444"
AMBER   = "#F59E0B"
INDIGO  = "#818CF8"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Noto Sans"],
    "axes.edgecolor": EDGE,
    "axes.linewidth": 0.9,
    "axes.titlesize": 11.0,
    "axes.titleweight": "bold",
    "axes.titlecolor": INK,
    "axes.labelsize": 9.0,
    "axes.labelcolor": "#D4D4DC",
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "xtick.labelsize": 8.4,
    "ytick.labelsize": 8.4,
    "legend.frameon": True,
    "legend.facecolor": PANEL,
    "legend.edgecolor": EDGE,
    "legend.fontsize": 7.9,
    "text.color": INK,
    "figure.facecolor": BG,
    "axes.facecolor": BG,
})


def make_dot_matrix_art():
    """
    Generate a high-resolution halftone dot-matrix illustration (108 x 24)
    inspired by 0xSero's Creation-of-Adam dot art:
    Two sleek diagonal geometric/organic waves converging on a glowing
    Blackwell GB202 SM120 128-bit die core (pure dot halftone ' .·:•●').
    """
    W, H = 108, 22
    chars = " .·:•●"
    grid = np.zeros((H, W), dtype=float)

    for y in range(H):
        ny = (y / (H - 1)) * 2.0 - 1.0  # -1..1
        for x in range(W):
            nx = (x / (W - 1)) * 2.0 - 1.0  # -1..1
            val = 0.0

            # Left reaching silicon bus / wave (like left hand silhouette made of circuit traces)
            if nx < -0.04:
                # Curved sweeping ridge reaching toward (-0.06, -0.05)
                cx = (nx + 0.05)
                ridge_y = -0.18 + 0.55 * (cx ** 2) - 0.14 * math.sin(nx * 5.2)
                d = abs(ny - ridge_y)
                # Broad sculpted silhouette tapering at fingertip near center
                width = 0.42 * min(1.0, abs(cx) * 2.2 + 0.16)
                if d < width:
                    t = 1.0 - (d / width) ** 1.7
                    # Add crisp horizontal silicon scan-line modulation
                    scan = 0.72 + 0.28 * math.cos(y * 1.9 + nx * 9.0)
                    # Sculpted finger/bus prongs near tip
                    prong = 1.0
                    if -0.35 < nx < -0.04:
                        prong = 0.65 + 0.35 * math.cos((ny - ridge_y) * 18.0)
                    val = max(val, t * scan * prong * (0.95 if nx > -0.82 else 0.65))

            # Right reaching Blackwell SM grid / wave reaching toward (+0.06, -0.05)
            if nx > 0.04:
                cx = (nx - 0.05)
                ridge_y = 0.14 - 0.48 * (cx ** 2) + 0.12 * math.cos(nx * 5.0)
                d = abs(ny - ridge_y)
                width = 0.44 * min(1.0, abs(cx) * 2.1 + 0.16)
                if d < width:
                    t = 1.0 - (d / width) ** 1.65
                    # Micro-grid SM tile texture on right side (architectural silicon!)
                    tile = 0.78 + 0.22 * (1.0 if ((x % 4 != 0) and (y % 2 == 0)) else -0.35)
                    val = max(val, t * tile * (0.96 if nx < 0.85 else 0.68))

            # Glowing central spark gap (128-bit SASS spark between left & right!)
            r_spark = math.hypot(nx * 1.6, (ny + 0.02) * 1.2)
            if r_spark < 0.24:
                spark = (1.0 - r_spark / 0.24) ** 1.4
                val = max(val, spark * 0.95)

            # Subtle isometric GB202 die grid ghost in far upper/lower corners
            if abs(nx) > 0.55 and abs(ny) > 0.52:
                if (x % 6 == 0) and (y % 3 == 0):
                    val = max(val, 0.20)

            grid[y, x] = np.clip(val, 0.0, 1.0)

    lines = []
    for y in range(H):
        row = []
        for x in range(W):
            v = grid[y, x]
            if v < 0.14:
                row.append(" ")
            else:
                idx = min(len(chars) - 1, int(v * (len(chars) - 1) + 0.35))
                row.append(chars[idx])
        lines.append("".join(row).rstrip())
    art = "\n".join(lines)
    open("/workspace/blackwellsmatter/assets/hero_art.txt", "w").write(art + "\n")
    return art


def fig1_dark():
    fig, ax = plt.subplots(figsize=(8.6, 4.1), dpi=300)
    metrics = ["Iso-Clock\n2400 MHz", "600 W Boost\n(3-rd avg)", "600 W Steady\n(3-rd avg)", "Live Solver\n-dp 14 (600 W)"]
    rc   = [17.711, 20.779, 19.477, 18.998]
    s9   = [19.165, 21.925, 20.995, 20.534]
    s10d = [21.563, 24.870, 23.163, 22.475]
    fs   = [21.904, 25.165, 23.476, 23.130]
    x = np.arange(len(metrics)); w = 0.19

    b1 = ax.bar(x - 1.5*w, rc,   w, label="RetiredCoder v4.0 (171 OPEX)", color=RC_C,  edgecolor=BG, lw=0.8)
    b2 = ax.bar(x - 0.5*w, s9,   w, label="Stage 9 v3 (cubit, 0 OPEX)",   color=S9_C,  edgecolor=BG, lw=0.8)
    b3 = ax.bar(x + 0.5*w, s10d, w, label="Stage 10 Drop-in (0 OPEX)",    color=S10_C, edgecolor=BG, lw=0.8)
    b4 = ax.bar(x + 1.5*w, fs,   w, label="Stage 10 Full-Stack (async)",  color=EM_C,  edgecolor=BG, lw=0.8)

    for bars, col, bold in [(b1, MUTED, False), (b2, "#93C5FD", False), (b3, "#7DD3FC", False), (b4, EM_HI, True)]:
        for bar in bars:
            h = bar.get_height()
            ax.text(bar.get_x()+bar.get_width()/2, h + 0.30, f"{h:.2f}",
                    ha="center", va="bottom", fontsize=7.5, fontweight="bold" if bold else "normal", color=col)

    for bar, g in zip(b4, ["+23.7%", "+21.1%", "+20.5%", "+21.8%"]):
        h = bar.get_height()
        ax.text(bar.get_x()+bar.get_width()/2, h + 2.05, g, ha="center", va="bottom",
                fontsize=7.3, fontweight="bold", color="#041A12",
                bbox=dict(boxstyle="round,pad=0.22", facecolor=EM_HI, edgecolor="none"))

    ax.annotate("Cool Boost: 25.36 GH/s\n(26.23 GH/s KernelA-only)",
                xy=(1 + 1.5*w, 27.6), xytext=(2.42, 27.5),
                fontsize=7.4, fontweight="bold", color=EM_HI,
                bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=0.08"))

    ax.set_ylabel("Throughput (GKeys/s = GH/s)", fontweight="bold")
    ax.set_title("RTX 5090 (170 SM, 600 W) — End-to-End Throughput Across Regimes", pad=40)
    ax.set_xticks(x); ax.set_xticklabels(metrics, fontweight="bold", color=INK)
    ax.set_ylim(0, 31.2)
    ax.yaxis.grid(True, linestyle="--", alpha=0.55, color=GRID); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    leg = ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.19), ncol=2, fontsize=7.8)
    for t in leg.get_texts(): t.set_color("#D4D4DC")
    fig.tight_layout()
    fig.savefig(f"{OUT}/fig1_5090_progression.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig2_dark():
    fig, ax = plt.subplots(figsize=(8.6, 3.45), dpi=300)
    stages = ["SM120 Pipe Floor\n(73x IMAD.WIDE)", "Stage 10 5090\n(unif_base, inv=7)", "Stage 9 v3\n(inv=7 convoy!)", "RetiredCoder v4.0\n(baseline equiv.)"]
    arith = np.array([41.11, 44.36, 44.36, 51.80])
    glue  = np.array([0.00,   8.08, 13.26, 13.80])
    recvw = np.array([0.00,   0.55,  3.36,  0.40])
    y = np.arange(len(stages)); h = 0.50

    ax.barh(y, arith, h, label="256-bit Modular Math (63 MulMod + 12 SqrAddMod)", color=S10_C, edgecolor=BG, lw=0.7)
    ax.barh(y, glue,  h, left=arith, label="SubMod / LDS / L2 / Recv||Send / Post Glue", color=INDIGO, edgecolor=BG, lw=0.7)
    ax.barh(y, recvw, h, left=arith+glue, label="Inverter Wait (Recv_w — 56w spin-convoy in S9v3)", color=CORAL, edgecolor=BG, lw=0.7)

    notes = [
        "41.1k cy (hardware IMAD.WIDE floor)",
        "53.0k cy (83.7% math, 94.2% MulMod floor!)",
        "61.0k cy (3.36k Recv_w + 12.5k local_inv)",
        "~66.0k cy (1-way MulMod + 62-IMAD SqrMod)",
    ]
    for i, (tot, note) in enumerate(zip(arith+glue+recvw, notes)):
        ax.text(tot + 0.9, y[i], note, va="center", ha="left", fontsize=7.9,
                fontweight="bold" if i == 1 else "normal",
                color=EM_HI if i == 1 else "#D4D4DC")

    ax.axvline(41.11, color=EM_HI, linestyle=":", lw=1.2, alpha=0.85)
    ax.set_yticks(y); ax.set_yticklabels(stages, fontweight="bold", color=INK)
    ax.set_xlabel("SM Cycles per Half-Iteration (thousands, SR_CLOCKLO on RTX 5090 @ 2400 MHz)", fontweight="bold")
    ax.set_title("Half-Iteration SM Cycle Budget — Approaching the Blackwell IMAD.WIDE Floor", pad=32)
    ax.set_xlim(0, 102)
    ax.xaxis.grid(True, linestyle="--", alpha=0.55, color=GRID); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    leg = ax.legend(loc="upper center", bbox_to_anchor=(0.48, 1.19), ncol=2, fontsize=7.5)
    for t in leg.get_texts(): t.set_color("#D4D4DC")
    fig.tight_layout()
    fig.savefig(f"{OUT}/fig2_cycle_budget.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig3_dark():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.6, 3.55), dpi=300)
    ws = [1, 2, 4, 6, 7, 8]
    cy_min = [32.11, 32.10, 31.92, 31.93, 32.39, 41.49]
    cy_max = [32.11, 32.31, 32.38, 42.41, 42.40, 43.20]
    cy_avg = [32.11, 32.20, 32.18, 38.70, 40.73, 42.38]

    ax1.fill_between(ws, cy_min, cy_max, color="#1D4ED8", alpha=0.28, label="Min–Max across warps")
    ax1.plot(ws, cy_avg, "-o", color="#60A5FA", lw=2.0, ms=5.2, label="Mean SM cy / InvMod256")
    ax1.plot(ws, cy_max, "--s", color=CORAL, lw=1.3, ms=4.0, label="Slowest warp (batch tail)")
    ax1.axhline(53.0, color=EM_HI, linestyle=":", lw=1.2)
    ax1.text(1.1, 53.7, "Producer T_half = 53.0k cy", fontsize=7.5, fontweight="bold", color=EM_HI)
    ax1.annotate("Solo SMSP\n32.2k cy", xy=(4, 32.18), xytext=(1.8, 26.2),
                 fontsize=7.4, fontweight="bold", color="#93C5FD",
                 arrowprops=dict(arrowstyle="->", color="#93C5FD", lw=0.9))
    ax1.annotate("2 warps/SMSP\n42.4k cy", xy=(8, 42.38), xytext=(5.2, 47.0),
                 fontsize=7.4, fontweight="bold", color="#FCA5A5",
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=0.9))
    ax1.set_title("A. opt_inv Latency vs SMSP Occupancy", fontsize=10.0)
    ax1.set_xlabel("Active Warps / Inverter SM (4 SMSPs/SM)", fontweight="bold")
    ax1.set_ylabel("SM Cycles / InvMod256 (thousands)", fontweight="bold")
    ax1.set_xticks(ws); ax1.set_ylim(24, 57.5)
    ax1.grid(True, linestyle="--", alpha=0.5, color=GRID)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    l1 = ax1.legend(loc="lower right", fontsize=6.9)
    for t in l1.get_texts(): t.set_color("#D4D4DC")

    w_cap = [42, 43, 44, 45, 46, 47, 48]
    gk_s6 = [21.729, 21.778, 21.815, 21.826, 21.849, 21.857, 21.839]
    ax2.plot(w_cap, gk_s6, "-o", color=EM_HI, lw=2.2, ms=5.8, label="2-Stream inv=6 (164 prod SM, s2k)")
    ax2.scatter([47], [21.857], s=95, color=EM_C, zorder=5)
    ax2.annotate("Peak: w=47 (21.90 GH/s\nwith kb164 + fast_loop)",
                 xy=(47, 21.857), xytext=(42.4, 22.18),
                 fontsize=7.3, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.22", facecolor="#072219", edgecolor=EM_C, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=0.9))
    ax2.axhline(21.563, color=S10_C, linestyle="--", lw=1.2, label="Stage 10 Drop-in (inv=7, 42w: 21.56)")
    ax2.axhline(19.165, color=CORAL, linestyle=":", lw=1.3, label="Stage 9 v3 (inv=7, 56w convoy: 19.17)")
    ax2.text(42.1, 19.32, "56-warp spin-convoy storm (-2.40 GH/s!)", fontsize=7.2, fontweight="bold", color="#FCA5A5")
    ax2.set_title("B. RTX 5090 Inverter Warp Cap Sweep (2400 MHz)", fontsize=10.0)
    ax2.set_xlabel("Total Active Inverter Warps (across 6 InvSMs)", fontweight="bold")
    ax2.set_ylabel("Total Throughput (GKeys/s)", fontweight="bold")
    ax2.set_xticks(w_cap); ax2.set_ylim(18.9, 22.85)
    ax2.grid(True, linestyle="--", alpha=0.5, color=GRID)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    l2 = ax2.legend(loc="center left", bbox_to_anchor=(0.01, 0.36), fontsize=6.9)
    for t in l2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout()
    fig.savefig(f"{OUT}/fig3_optinv_and_convoy.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig4_dark():
    fig, ax1 = plt.subplots(figsize=(8.6, 3.65), dpi=300)
    mb_iso  = [74, 78, 81, 85, 89]
    psm_iso = [139.00, 139.07, 138.80, 138.46, 133.58]
    mb_600  = [72.5, 81, 83, 85, 87, 89]
    clk_600 = [2610, 2580, 2475, 2385, 2325, 2287]

    ax1.axvspan(70, 81.2, color="#10B981", alpha=0.09)
    ax1.axvspan(81.2, 85.2, color="#F59E0B", alpha=0.11)
    ax1.axvspan(85.2, 91.5, color="#EF4444", alpha=0.11)

    l1 = ax1.plot(mb_iso, psm_iso, "-o", color="#60A5FA", lw=2.3, ms=6.0,
                  label="Iso-Clock Efficiency @ 2400 MHz (MKeys/s/prod-SM, left)")
    ax1.set_xlabel("Active L2 Working Set on RTX 5090 — 96 MB Physical L2 (MB)", fontweight="bold")
    ax1.set_ylabel("Iso-Clock Efficiency (MKeys/s / prod-SM)", fontweight="bold", color="#93C5FD")
    ax1.tick_params(axis="y", labelcolor="#93C5FD")
    ax1.set_ylim(128.5, 143.8); ax1.set_xlim(70.5, 91.2)
    ax1.grid(True, linestyle="--", alpha=0.45, color=GRID)
    ax1.spines["top"].set_visible(False)

    ax2 = ax1.twinx()
    l2 = ax2.plot(mb_600, clk_600, "-s", color=CORAL, lw=2.4, ms=6.0,
                  label="Unconstrained 600 W Steady SM Clock (MHz, right)")
    ax2.set_ylabel("600 W Steady SM Clock (MHz)", fontweight="bold", color="#FCA5A5")
    ax2.tick_params(axis="y", labelcolor="#FCA5A5")
    ax2.set_ylim(2220, 2745); ax2.spines["top"].set_visible(False)

    ax1.text(75.8, 143.2, "SAFE ZONE (<81 MB)\n0 GDDR7 spill, 2610 MHz", ha="center", va="top",
             fontsize=7.5, fontweight="bold", color=EM_HI)
    ax1.text(83.2, 143.2, "POWER CLIFF\n81–85 MB (-225 MHz!)", ha="center", va="top",
             fontsize=7.4, fontweight="bold", color="#FCD34D")
    ax1.text(88.3, 143.2, "CYCLE + PWR\nTHRASH (>85 MB)", ha="center", va="top",
             fontsize=7.4, fontweight="bold", color="#FCA5A5")

    ax2.annotate("GS=24 Champion\n72.5 MB @ 2610 MHz", xy=(72.5, 2604), xytext=(72.0, 2445),
                 fontsize=7.5, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.24", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0))
    ax2.annotate("GS=28 (166 SM)\n89 MB -> 2287 MHz (-323 MHz!)", xy=(88.85, 2287), xytext=(79.5, 2248),
                 fontsize=7.4, fontweight="bold", color="#FCA5A5",
                 bbox=dict(boxstyle="round,pad=0.24", facecolor="#290D0E", edgecolor=CORAL, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0))

    lines = l1 + l2
    leg = ax1.legend(lines, [l.get_label() for l in lines], loc="upper center", bbox_to_anchor=(0.5, 1.16), ncol=2, fontsize=7.4)
    for t in leg.get_texts(): t.set_color("#D4D4DC")
    ax1.set_title("The Two-Faced L2 Cliff on RTX 5090: DRAM Power Throttling Hits Before Cycle Stalls", pad=30)
    fig.tight_layout()
    fig.savefig(f"{OUT}/fig4_l2_power_cliff.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig5_dark():
    fig, ax = plt.subplots(figsize=(8.6, 3.6), dpi=300)
    labels = ["RetiredCoder\nv4.0 (inv=7)", "Stage 6\n(1-way cubit)", "Stage 9 v3\n(2-way drop-in)", "Stage 10\nDrop-in (Track A)", "Track B v1\n(GS28+inv4+KBt)", "Track B v2\n(Full Stack s4k)"]
    vals_1582 = [13.027, 14.462, 15.616, 15.900, 16.306, 16.511]
    vals_1672 = [13.809, 15.285, 16.523, 16.805, 17.253, 17.450]
    colors    = [RC_C, "#3B82F6", "#2563EB", S10_C, "#059669", EM_C]
    x = np.arange(len(labels)); w = 0.55
    bars = ax.bar(x, vals_1672, w, color=colors, edgecolor=BG, lw=0.8)

    for i, (bar, v67, v58) in enumerate(zip(bars, vals_1672, vals_1582)):
        pct = 100.0 * (v58 / vals_1582[0] - 1.0)
        pstr = "baseline" if i == 0 else f"+{pct:.1f}%"
        ax.text(bar.get_x()+bar.get_width()/2, v67 + 0.25, f"{v67:.2f} GH/s",
                ha="center", va="bottom", fontsize=7.9,
                fontweight="bold" if i >= 3 else "normal",
                color=EM_HI if i == 5 else "#E2E8F0")
        ax.text(bar.get_x()+bar.get_width()/2, v67 - 1.25, pstr,
                ha="center", va="center", fontsize=7.5, fontweight="bold", color="#FFFFFF")
        ax.text(bar.get_x()+bar.get_width()/2, 0.9, f"{v58:.2f}\n@1582",
                ha="center", va="bottom", fontsize=6.8, color="#E2E8F0", alpha=0.85)

    ax.annotate("Track A Drop-in\n(+22.1% vs RC)", xy=(3, 18.05), xytext=(1.8, 20.1),
                fontsize=7.4, fontweight="bold", color="#7DD3FC",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#082436", edgecolor=S10_C, lw=0.8),
                arrowprops=dict(arrowstyle="->", color=S10_C, lw=0.9))
    ax.annotate("Track B v2 Champion\n+26.74% iso-clock vs RC!", xy=(5, 18.70), xytext=(3.55, 20.2),
                fontsize=7.6, fontweight="bold", color=EM_HI,
                bbox=dict(boxstyle="round,pad=0.24", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0))

    ax.set_ylabel("Total Throughput @ 1672 MHz (GKeys/s)", fontweight="bold")
    ax.set_title("RTX PRO 6000 Blackwell (188 SM, 128 MB L2) — Pure Iso-Clock Progression", pad=10)
    ax.set_xticks(x); ax.set_xticklabels(labels, fontweight="bold", color=INK, fontsize=8.0)
    ax.set_ylim(0, 22.5)
    ax.yaxis.grid(True, linestyle="--", alpha=0.55, color=GRID); ax.set_axisbelow(True)
    ax.spines["top"].set_visible(False); ax.spines["right"].set_visible(False)
    fig.tight_layout()
    fig.savefig(f"{OUT}/fig5_pro6000_isoclock.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig6_dark():
    fig, ax = plt.subplots(figsize=(8.6, 3.15), dpi=300)
    ax.set_xlim(0, 100); ax.set_ylim(0, 38); ax.axis("off")

    def box(x, y, w, h, text, fc, ec, tc=INK, fs=7.2, bold=True):
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.35,rounding_size=0.8", facecolor=fc, edgecolor=ec, lw=1.0)
        ax.add_patch(p)
        ax.text(x+w/2, y+h/2, text, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", color=tc)

    ax.text(1.0, 35.5, "A. RetiredCoder v4.0 — Synchronous Monolithic Loop (163 Prod + 7 Inv SM, STEP=1000)", fontsize=8.9, fontweight="bold", color=MUTED)
    ax.text(1.0, 30.2, "GPU\n(null)", fontsize=7.4, fontweight="bold", color=MUTED, va="center")
    ax.text(1.0, 24.0, "CPU\nHost", fontsize=7.4, fontweight="bold", color=MUTED, va="center")

    box(8, 28.0, 29, 4.4, "Monolithic KernelA (170 SM, 56 inv w)\n~49.7 ms (171 OPEX)", "#27272F", "#52525E", fs=6.9)
    box(37.5, 28.0, 5.2, 4.4, "KB\n1.4", "#32323D", "#52525E", fs=6.7)
    box(43.2, 28.0, 2.2, 4.4, "C", "#3F3F4D", "#646474", fs=6.7)
    box(46.0, 28.0, 10.5, 4.4, "GPU IDLE\n~1.5–2.0 ms!", "#2A1215", CORAL, tc="#FCA5A5", fs=6.9)
    box(57.2, 28.0, 29, 4.4, "Monolithic KernelA (iter t+1)", "#27272F", "#52525E", fs=6.9)
    box(86.7, 28.0, 5.2, 4.4, "KB", "#32323D", "#52525E", fs=6.7)
    box(92.4, 28.0, 6.2, 4.4, "IDLE", "#2A1215", CORAL, tc="#FCA5A5", fs=6.7)

    box(46.0, 22.0, 10.5, 4.0, "D2H + AddPts\n+ dbg/lcnt sync", "#2A1F0B", AMBER, tc="#FCD34D", fs=6.5)
    ax.annotate("", xy=(46.2, 26.2), xytext=(45.2, 28.0), arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.0))
    ax.annotate("", xy=(57.2, 28.0), xytext=(56.4, 26.0), arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.0))

    ax.plot([1, 99], [19.6, 19.6], linestyle="--", color=GRID, lw=1.0)

    ax.text(1.0, 17.2, "B. Stage 10 Full-Stack (rckangaroo_5090_full) — 2-Stream + Double-Buffered Async Pipeline (STEP=2000)", fontsize=8.9, fontweight="bold", color=EM_HI)
    ax.text(1.0, 13.0, "streamInv\n(hi-prio)", fontsize=7.0, fontweight="bold", color="#7DD3FC", va="center")
    ax.text(1.0,  7.7, "streamA\n(164 SM)", fontsize=7.0, fontweight="bold", color=EM_HI, va="center")
    ax.text(1.0,  2.5, "streamDma\n+ CPU", fontsize=7.0, fontweight="bold", color="#A5B4FC", va="center")

    box(11, 11.2, 36.5, 3.6, "KernelInv (6 SM, 47w K=1, 0 KB LDS, MAX_WARPS=2048)", "#082A3F", S10_C, tc="#E0F2FE", fs=6.9)
    box(11,  6.0, 36.5, 3.8, "ka5090_fast (164 SM, GS=24, cSlots=20, 60MB L2) -> DPs_dev[0]", "#063526", EM_C, tc="#ECFDF5", fs=6.8)
    box(48.0, 6.0, 5.2, 3.8, "KB_t\n164", "#064E3B", EM_HI, tc="#ECFDF5", fs=6.6)
    box(53.6, 6.0, 2.0, 3.8, "C", "#0D5944", EM_HI, tc="#ECFDF5", fs=6.5)

    box(56.0, 11.2, 36.5, 3.6, "KernelInv (iter t+1, queued ahead — 0.00 ms host bubble!)", "#082A3F", S10_C, tc="#E0F2FE", fs=6.9)
    box(56.0,  6.0, 36.5, 3.8, "ka5090_fast (iter t+1) -> DPs_dev[1]  (2-in-flight queue!)", "#063526", EM_C, tc="#ECFDF5", fs=6.8)
    box(93.0,  6.0, 5.5, 3.8, "KB_t+C", "#064E3B", EM_HI, tc="#ECFDF5", fs=6.4)

    box(55.8, 0.8, 22.8, 3.6, "Pinned D2H (0.12 ms) + AddPointsToList\n100% hidden under GPU iter t+1", "#1B1B3A", INDIGO, tc="#E0E7FF", fs=6.3)
    ax.annotate("", xy=(55.8, 3.6), xytext=(55.0, 6.0), arrowprops=dict(arrowstyle="->", color=INDIGO, lw=1.1))
    ax.text(80.2, 2.6, "0.00 ms GPU idle gap\n+655 MKeys/s live vs Drop-in\n(+4,132 MKeys/s vs RC!)",
            fontsize=6.9, fontweight="bold", color=EM_HI, va="center")

    fig.tight_layout()
    fig.savefig(f"{OUT}/fig6_pipeline_arch.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig7_sm120_alu_subunits():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    fig.patch.set_facecolor(BG)

    # Panel A: SM120 ALU Subunit Pairing Throughput (RTX PRO 6000, 16w = 4w/SMSP)
    labels = [
        "Any single class\n(IMAD/HFMA2/LOP3/SHF)",
        "Within Class A\n(IMAD | HFMA2)",
        "Within Port B\n(LOP3 | PRMT / SHF)",
        "A | B both 3-src EOE\n(IMAD3 | LOP3_3 · RF)",
        "MUL1 3-bit down\n(48:36:17 ucb3)",
        "A | B mixed 3+2 src\n(IMAD3 | LOP3_2 · RF)",
        "A | B 2-src RF-clean\n(IMAD | LOP3/PRMT/SHF)",
    ]
    vals = [0.50, 0.50, 0.50, 0.653, 0.745, 0.790, 0.978]
    cols = [RC_C, RC_C, RC_C, AMBER, INDIGO, S10_C, EM_C]
    y = np.arange(len(labels))
    bars = ax1.barh(y, vals, height=0.62, color=cols, edgecolor=BG, linewidth=0.8)
    ax1.axvline(0.50, color=MUTED, linestyle="--", linewidth=0.9, alpha=0.6)
    ax1.axvline(1.00, color=EM_HI, linestyle=":", linewidth=0.9, alpha=0.5)
    for b, v in zip(bars, vals):
        ax1.text(v + 0.015, b.get_y() + b.get_height()/2, f"{v:.2f}" if v == 0.50 else f"{v:.3f}",
                 va="center", fontsize=8.0, fontweight="bold", color=EM_HI if v >= 0.9 else INK)
    ax1.set_yticks(y); ax1.set_yticklabels(labels, fontsize=7.6, color="#D4D4DC")
    ax1.set_xlim(0, 1.08)
    ax1.set_xlabel("Combined instr / cycle / SMSP scheduler")
    ax1.set_title("A. SM120 Hidden ALU Subunit Map (1680 MHz)", pad=8, fontsize=9.8)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: HMMA x EXL3-ALU Quadrant Sharing & Y=1 Yield-Flag Skew Collapse
    cats = ["Cross-Quad\n(0,1)/(0,2)/(0,3)", "Same-Quad\n(0,4) Y=0", "Warp-Spec 8+4\nHMMA Y=0", "Warp-Spec 8+4\nHMMA Y=1"]
    sw = [2.000, 1.775, 1.78, 1.82]
    skew = [0.0, 12.0, 26.0, 0.02]
    x = np.arange(len(cats))
    b_sw = ax2.bar(x - 0.17, sw, width=0.33, color=[S10_C, AMBER, CORAL, EM_C], edgecolor=BG, label="Combined streams (S/W)")
    ax2_r = ax2.twinx()
    b_sk = ax2_r.bar(x + 0.17, skew, width=0.33, color=["#2B2B36", "#5C3A16", "#7F1D1D", "#065F46"],
                     edgecolor=[EDGE, AMBER, CORAL, EM_HI], linewidth=1.0, hatch="///", label="Warp completion skew (%)")

    for b, v in zip(b_sw, sw):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.03, f"{v:.2f}" if v != 2.0 else "2.00",
                 ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=INK)
    for b, v in zip(b_sk, skew):
        lbl = f"{v:.2f}%" if v == 0.02 else f"{v:.0f}%"
        ax2_r.text(b.get_x() + b.get_width()/2, v + 0.8, lbl,
                   ha="center", va="bottom", fontsize=7.6, fontweight="bold",
                   color=EM_HI if v == 0.02 else ("#FCA5A5" if v >= 20 else MUTED))

    ax2.set_xticks(x); ax2.set_xticklabels(cats, fontsize=7.6)
    ax2.set_ylim(0, 2.55); ax2_r.set_ylim(0, 34)
    ax2.set_ylabel("Combined Streams (S/W)", color="#D4D4DC")
    ax2_r.set_ylabel("Intra-Quad Warp Skew (%)", color="#FCA5A5")
    ax2_r.tick_params(axis="y", colors="#FCA5A5")
    ax2.set_title("B. HMMA × EXL3-ALU Quadrants & Y=1 Skew Collapse", pad=8, fontsize=9.8)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2_r.spines["top"].set_visible(False)
    ax2_r.spines["right"].set_color(EDGE)

    ax2_r.annotate("Y=1 on HMMA:\n26% -> 0.02% skew!", xy=(3.17, 3.2), xytext=(0.45, 29.0),
                   color=EM_HI, fontsize=7.6, fontweight="bold", zorder=10,
                   bbox=dict(boxstyle="round,pad=0.32", fc="#08241C", ec=EM_C, lw=1.0),
                   arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.25, connectionstyle="arc3,rad=-0.16"))

    fig.tight_layout()
    fig.savefig(f"{OUT}/fig7_sm120_alu_subunits.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig8_glm53_exl3_sass():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))
    fig.patch.set_facecolor(BG)

    # Panel A: GLM-5.3 753B Cold Prefill (8x RTX PRO 6000, TP4xPP2)
    ctxs = ["131K Cold", "262K Cold", "500K Cold"]
    nvfp4 = [5425, 4621, 3700]
    prior = [4801, 4231, 3700]
    ws8v3 = [6023, 5722, 5261]
    x = np.arange(len(ctxs)); w = 0.25
    b1 = ax1.bar(x - w, nvfp4, w, color=RC_C, label="NVFP4 baseline (300 W)")
    b2 = ax1.bar(x,     prior, w, color=S9_C, label="EXL3 3.24 prior (375 W)")
    b3 = ax1.bar(x + w, ws8v3, w, color=EM_C, label="EXL3 ws8-v3 + det-gather")

    deltas = ["+25.5% vs EXL3\n+11% vs NVFP4", "+35.2% vs EXL3\n+23.8% vs NVFP4", "+42.2%"]
    for i, (b, v) in enumerate(zip(b3, ws8v3)):
        ax1.text(b.get_x() + b.get_width()/2, v + 100, f"{v:,}", ha="center", va="bottom",
                 fontsize=8.0, fontweight="bold", color=EM_HI)
    for bars in (b1, b2):
        for b in bars:
            v = b.get_height()
            ax1.text(b.get_x() + b.get_width()/2, v + 80, f"{v:,}", ha="center", va="bottom",
                     fontsize=7.0, color=MUTED)

    ax1.set_xticks(x); ax1.set_xticklabels(ctxs, fontweight="bold")
    ax1.set_ylim(0, 7200)
    ax1.set_ylabel("Cold Prefill Throughput (tok/s)")
    ax1.set_title("A. GLM-5.3 753B Prefill — ws8-v3 SASS (8× PRO 6000)", pad=8, fontsize=9.6)
    ax1.legend(loc="upper right", fontsize=7.3)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: m8_l2ef (L2::evict_first SASS) Decode Step Latency (8x PRO 6000)
    concs = ["C=8", "C=16", "C=32"]
    base_ms = [48.85, 67.15, 90.40]
    l2ef_ms = [45.15, 62.00, 84.85]
    pct = ["-7.6%", "-7.7%", "-6.1%"]
    x2 = np.arange(len(concs)); w2 = 0.32
    r1 = ax2.bar(x2 - w2/2, base_ms, w2, color=S9_C, label="Baseline EXL3 decode")
    r2 = ax2.bar(x2 + w2/2, l2ef_ms, w2, color=EM_C, label="m8_l2ef (UR6:UR7=0x12f00000)")
    for b, v in zip(r1, base_ms):
        ax2.text(b.get_x() + b.get_width()/2, v + 1.4, f"{v:.1f} ms", ha="center", fontsize=7.5, color=MUTED)
    for b, v, p in zip(r2, l2ef_ms, pct):
        ax2.text(b.get_x() + b.get_width()/2, v + 1.4, f"{v:.1f} ms", ha="center", fontsize=7.8, fontweight="bold", color=INK)
        ax2.text(b.get_x() + b.get_width()/2, v - 8.5, p, ha="center", fontsize=7.6, fontweight="bold", color="#041F17",
                 bbox=dict(boxstyle="round,pad=0.18", fc=EM_HI, ec="none"))

    ax2.text(0.03, 0.77, "-53% to -56% KV L2 eviction\nmean|dlp| = 0.0000 · top-1 = 1.000",
             transform=ax2.transAxes, va="top", fontsize=7.5, fontweight="bold", color=EM_HI,
             bbox=dict(boxstyle="round,pad=0.32", fc="#08241C", ec=EM_C, lw=0.9))

    ax2.set_xticks(x2); ax2.set_xticklabels(concs, fontweight="bold")
    ax2.set_ylim(0, 122)
    ax2.set_ylabel("Decode Step Latency (ms/step, lower is better)")
    ax2.set_title("B. m8_l2ef L2::evict_first Decode SASS (8× PRO 6000)", pad=8, fontsize=9.6)
    ax2.legend(loc="upper left", fontsize=7.3)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(f"{OUT}/fig8_glm53_exl3_sass.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig9_zplane_dcc_tiers():
    """Note #006 Figure 1: Blackwell L2-ROP 4-Tier DCC Algorithm & SM120/B300 Bandwidth Boundary."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.55), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Physical DRAM traffic fraction (lower is better!) across the 4 reverse-engineered DCC tiers
    tiers = [
        "Tier 0: Zero-Clear\n(all-zero 128B)",
        "Tier 1: 4:1 DCC\n(const / Δ32<=15)",
        "Tier 2: 2:1 DCC\n(8b range <= 3)",
        "Tier Z: Sparse 0s\n(>=75% zero B)",
        "Uncompressed\n(range >= 7 / raw)",
    ]
    sm120_frac = [0.000, 0.254, 0.500, 0.460, 1.000]
    b300_frac  = [0.105, 0.369, 0.500, 0.630, 1.000]

    y = np.arange(len(tiers))
    h = 0.35
    b_sm = ax1.barh(y - h/2, sm120_frac, h, color=EM_C, edgecolor=BG, lw=0.8, label="SM120 (RTX PRO 6000 GDDR7)")
    b_b3 = ax1.barh(y + h/2, b300_frac,  h, color=S10_C, edgecolor=BG, lw=0.8, label="B300 (SXM6 HBM3e)")

    sm_lbls = ["0.000 (TMA 8.74 TB/s!)", "0.254 (3.94×)", "0.50 (2:1 cliff @ r<=3)", "0.42–0.51 (1.97–2.38×)", "1.000 (1.0×)"]
    b3_lbls = ["0.105 (TMA 13.11 TB/s!)", "0.369 (2.71×)", "0.50 (2:1 cliff @ r<=3)", "0.59–0.67 (1.50–1.69×)", "1.000 (1.0×)"]
    for bar, txt, is_t0 in zip(b_sm, sm_lbls, [True, False, False, False, False]):
        v = bar.get_width()
        ax1.text(v + 0.025, bar.get_y() + bar.get_height()/2, txt,
                 va="center", ha="left", fontsize=7.1,
                 fontweight="bold" if is_t0 else "normal",
                 color=EM_HI if is_t0 else "#D4D4DC")
    for bar, txt, is_t0 in zip(b_b3, b3_lbls, [True, False, False, False, False]):
        v = bar.get_width()
        ax1.text(v + 0.025, bar.get_y() + bar.get_height()/2, txt,
                 va="center", ha="left", fontsize=7.1,
                 fontweight="bold" if is_t0 else "normal",
                 color="#7DD3FC" if is_t0 else MUTED)

    ax1.set_yticks(y); ax1.set_yticklabels(tiers, fontsize=7.6, color=INK, fontweight="bold")
    ax1.invert_yaxis()
    ax1.set_xlim(0, 1.62)
    ax1.set_xlabel("Physical DRAM Traffic Fraction (lower = stronger HW compression)")
    ax1.set_title("A. Blackwell L2-ROP 4-Tier DCC Model (COMP_GENERIC=1)", pad=34, fontsize=9.5)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.48, 1.105), ncol=2, fontsize=6.9)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: SM120 vs B300 Architectural Boundary
    cats = [
        "SM120 BF16 GEMV\n(ZP-12+4 vs 1.94 TB/s)",
        "SM120 FP32 AdamW v\n(ZP-24+8 vs 1.94 TB/s)",
        "SM120 KV-Cache Read\n(512 MiB vs 1.91 TB/s)",
        "B300 Pure TMA Load\n(ZP-12+4 vs 6.55 TB/s)",
        "B300 Dense UTCHMMA\n(LDG ZP vs cuBLAS B=64)",
    ]
    ratios = [2580.0 / 1940.0, 2545.1 / 1941.8, 2361.7 / 1913.5, 7943.8 / 6553.6, 114.69 / 198.62]
    cols   = [EM_C, EM_C, S10_C, INDIGO, CORAL]
    ann    = [
        "2,580 GB/s (+33.0%)",
        "2,545 GB/s (+31.1%)",
        "2,362 GB/s (+23.4%)",
        "7,944 GB/s (+21.2%, >7.67 TB/s spec!)",
        "198.6 vs 114.7 µs (0.58×: SMEM unpack)",
    ]
    y2 = np.arange(len(cats))
    bars2 = ax2.barh(y2, ratios, height=0.56, color=cols, edgecolor=BG, lw=0.8)
    ax2.axvline(1.0, color=AMBER, linestyle="--", lw=1.1, alpha=0.85)
    ax2.text(1.02, -0.44, "1.00× baseline", fontsize=6.9, fontweight="bold", color="#FCD34D", va="bottom", ha="left")

    for i, (b, r, txt) in enumerate(zip(bars2, ratios, ann)):
        if i == 4:
            ax2.text(r + 0.03, b.get_y() + b.get_height()/2, txt,
                     va="center", ha="left", fontsize=6.9, fontweight="bold", color="#FCA5A5",
                     bbox=dict(boxstyle="round,pad=0.14", fc=BG, ec="none", alpha=0.85))
        else:
            ax2.text(r + 0.03, b.get_y() + b.get_height()/2, txt,
                     va="center", ha="left", fontsize=7.1, fontweight="bold",
                     color=EM_HI if i < 2 else ("#A5B4FC" if i == 3 else "#7DD3FC"))

    ax2.set_yticks(y2); ax2.set_yticklabels(cats, fontsize=7.4, color=INK, fontweight="bold")
    ax2.invert_yaxis()
    ax2.set_ylim(4.65, -0.75)
    ax2.set_xlim(0, 2.38)
    ax2.set_xlabel("Effective Speedup vs Uncompressed Physical Wall / Baseline")
    ax2.set_title("B. Zero-Plane Wins & Honest B300 UTCHMMA Boundary", pad=28, fontsize=9.5)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_zplane_dcc_tiers.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig10_zplane_28wins():
    """Note #006 Figure 2: 28/28 Verified SM120 Wins vs NVIDIA cuBLAS BF16 (Cold-L2)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.45), dpi=300, gridspec_kw={"width_ratios": [1.22, 1.0]})
    fig.patch.set_facecolor(BG)

    tensors = [
        "DS4.1\nhead\n640M",
        "DS4.1\nembed\n640M",
        "Qwen3.5\nembed\n485M",
        "Qwen3.5\nqkv\n216M",
        "apex\no_proj\n128M",
        "apex\ngate\n96M",
        "apex\ndown\n96M",
    ]
    cublas_bw = [1761.7, 1761.7, 1532.8, 1874.4, 1820.4, 1755.4, 1694.9]
    raw_bw    = [1938.9, 1938.9, 1925.0, 1906.8, 1820.4, 1820.4, 1694.9]
    zp_bw     = [2560.0, 2560.0, 2560.0, 2457.6, 2340.6, 2048.0, 2137.0]

    x = np.arange(len(tensors))
    w = 0.27
    ax1.bar(x - w, cublas_bw, w, color=RC_C,  edgecolor=BG, lw=0.7, label="cuBLAS BF16 (cold-L2)")
    ax1.bar(x,     raw_bw,    w, color=S9_C,  edgecolor=BG, lw=0.7, label="RAW LDG.256 BF16")
    b_zp = ax1.bar(x + w, zp_bw, w, color=EM_C, edgecolor=BG, lw=0.7, label="Zero-Plane 12+4 (COMP=1)")

    ax1.axhline(1940.0, color=CORAL, linestyle="--", lw=1.35, zorder=4)
    ax1.annotate("Physical GDDR7 Peak\n(1,940 GB/s)", xy=(5.55, 1940.0), xytext=(5.55, 2670),
                 ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#FCA5A5",
                 bbox=dict(boxstyle="round,pad=0.22", fc="#260D10", ec=CORAL, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0), zorder=6)

    for bar, v in zip(b_zp, zp_bw):
        ax1.text(bar.get_x() + bar.get_width()/2, v + 38, f"{v:.0f}",
                 ha="center", va="bottom", fontsize=6.9, fontweight="bold", color=EM_HI)

    ax1.set_xticks(x); ax1.set_xticklabels(tensors, fontsize=6.9, fontweight="bold", color=INK)
    ax1.set_ylabel("Effective Logical Bandwidth (GB/s)")
    ax1.set_ylim(0, 3160)
    ax1.set_title("A. SM120 B=1 BF16 GEMV vs Physical GDDR7 Wall", pad=34, fontsize=9.5)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.105), ncol=3, fontsize=6.8)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: 7x4 Speedup Heatmap (28/28 wins vs cuBLAS BF16)
    speedups = np.array([
        [1.453, 1.341, 1.323, 1.139],
        [1.453, 1.331, 1.323, 1.139],
        [1.670, 1.340, 1.330, 1.074],
        [1.311, 1.311, 1.311, 1.073],
        [1.286, 1.125, 1.161, 1.121],
        [1.167, 1.208, 1.208, 1.076],
        [1.261, 1.208, 1.208, 1.160],
    ])
    short_names = [
        "DS4.1 head", "DS4.1 embed", "Qwen3.5 emb", "Qwen3.5 qkv",
        "apex o_proj", "apex gate", "apex down",
    ]
    ax2.imshow(speedups, cmap="YlGn", vmin=1.00, vmax=1.70, aspect="auto")
    for r in range(speedups.shape[0]):
        for c in range(speedups.shape[1]):
            val = speedups[r, c]
            txt_col = "#FFFFFF" if val >= 1.50 else "#041A12"
            ax2.text(c, r, f"{val:.3f}×", ha="center", va="center",
                     fontsize=7.8, fontweight="bold", color=txt_col)
    ax2.set_xticks(range(4)); ax2.set_xticklabels(["B=1", "B=2", "B=4", "B=8"], fontsize=8.0, fontweight="bold", color=INK)
    ax2.set_yticks(range(7)); ax2.set_yticklabels(short_names, fontsize=7.6, fontweight="bold", color=INK)
    ax2.set_title("B. 28/28 Wins vs cuBLAS BF16 (0 Bit Diffs)", pad=26, fontsize=9.5)
    for sp in ax2.spines.values(): sp.set_color(EDGE)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_zplane_28wins.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig11_b300_fa4_causal():
    """Note #007 Figure 1: Live 148-SM B300 Causal FA4 Ladder, Negative Control & Isolated Speedups."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.6, 4.35), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Causal FA4 Ladder (Arm A -> D + Arm E negative control)
    arms = ["Arm A\n16x256b\nscalar", "Arm B\n32x32b\nscalar", "Arm C\n+FFMA2\n+EX2.F32", "Arm D\n+CREDUX\n(Full Opt)", "Arm E\nEX2.BF16x2\n(Neg Ctrl)"]
    tflops = [682.90, 726.03, 752.43, 765.42, 696.70]
    cols   = [RC_C, S9_C, S10_C, EM_C, CORAL]
    x = np.arange(len(arms))
    bars = ax1.bar(x, tflops, width=0.58, color=cols, edgecolor=BG, lw=0.8)

    step_tags = ["baseline", "+6.32%\n(15/15)", "+3.64%\n(15/15)", "+1.73%\n(15/15)", "-9.86%!\n(0/15)"]
    for i, (b, tf, tag) in enumerate(zip(bars, tflops, step_tags)):
        ax1.text(b.get_x() + b.get_width()/2, tf + 9, f"{tf:.1f} TF",
                 ha="center", va="bottom", fontsize=7.6, fontweight="bold",
                 color=EM_HI if i == 3 else ("#FCA5A5" if i == 4 else INK))
        ax1.text(b.get_x() + b.get_width()/2, tf - 34, tag,
                 ha="center", va="center", fontsize=6.9, fontweight="bold",
                 color="#041A12" if i in (2, 3) else "#FFFFFF")

    ax1.annotate("Direct A->D: 1.1235× (682.2 -> 766.4 TF)\nClosure vs A->B->C->D (1.1210×): 0.22%!",
                 xy=(3, 782), xytext=(0.10, 845),
                 fontsize=7.1, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.10"))

    ax1.set_xticks(x); ax1.set_xticklabels(arms, fontsize=7.3, fontweight="bold", color=INK)
    ax1.set_ylim(560, 895)
    ax1.set_ylabel("Measured Throughput (TFLOPS, 148 SMs)")
    ax1.set_title("A. Causal 148-SM B300 FA4 Ladder (AB/BA Cold-L2)", pad=10, fontsize=9.6)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: Isolated B300 Silicon Law Speedups
    laws = [
        "CREDUX.MAX.F32 vs SHFL5\n(32L FlashDecoding G0->G1)",
        "LDTM.32x32b vs 16x256b\n(Raw TMEM Read BW Cliff)",
        "FP8 UTCQMMA Zero-Prom\n(Native E8M25 F0->F1)",
        "2W/SMSP FFMA2 | EX2\n(Softmax+Rescale H0->H1)",
        "Full FA4 E2E Opt (A->D)\n(148 SM, 2,368 CTAs)",
        "MUFU.EX2.BF16x2 (D->E)\n(Negative Control, 0/15)",
    ]
    spds = [4.0426, 2.250, 1.7813, 1.1452, 1.1235, 0.9102]
    lcols = [EM_C, S10_C, INDIGO, S9_C, EM_C, CORAL]
    ltxt  = [
        "4.04× (389->96 µs)",
        "2.25× (435.6 vs 193.6 B/cy)",
        "1.78× (681->1,212 TF)",
        "1.15× (unrolled 1.31×)",
        "1.12× (-11.0% wall)",
        "0.91× (-9.86% REGRESS)",
    ]
    y2 = np.arange(len(laws))
    bars2 = ax2.barh(y2, spds, height=0.58, color=lcols, edgecolor=BG, lw=0.8)
    ax2.axvline(1.0, color=AMBER, linestyle="--", lw=1.1, alpha=0.85)

    for i, (b, v, t) in enumerate(zip(bars2, spds, ltxt)):
        ax2.text(v + 0.08, b.get_y() + b.get_height()/2, t,
                 va="center", ha="left", fontsize=7.2, fontweight="bold",
                 color="#FCA5A5" if i == 5 else (EM_HI if i in (0, 4) else "#E2E8F0"))

    ax2.set_yticks(y2); ax2.set_yticklabels(laws, fontsize=7.3, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 5.55)
    ax2.set_xlabel("Verified Speedup on Live B300 Silicon (15/15 AB/BA)")
    ax2.set_title("B. Five B300 Microarchitectural Laws Verified Live", pad=10, fontsize=9.6)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_b300_fa4_causal.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig12_b300_sass_audit():
    """Note #007 Figure 2: 36-Kernel Shipping B300 SASS Audit & B300 vs SM120 SMSP Port Map."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.55), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Hardware cycles per MUFU.EX2 across real shipping B300 attention kernels
    kernels = [
        "fa4_fwd_hdim64\n(CuteDSL sm_103a)",
        "fmha_cutlass_fwd_e0\n(BF16 256×128)",
        "fmha_cutlass_fwd_e1\n(MLA 256×128×192)",
        "phase1_decode_k512\n(FlashMLA FP8)",
        "phase1_prefill_k512\n(FlashMLA FP8)",
        "fmha_cutlass_bwd_e1\n(split 16x32b LDTM)",
        "v32 / model1\n(DeepSeek FlashMLA)",
        "fmha_cutlass_bwd_e0\n(66 scalar FMUL)",
    ]
    cy_ex2 = [5.46, 8.48, 8.78, 8.97, 9.21, 10.64, 11.15, 12.64]
    kcols  = [EM_C, S10_C, S10_C, AMBER, AMBER, CORAL, CORAL, CORAL]
    notes  = [
        "5.46 (0 B2B, 1:2 gold!)",
        "8.48 (144 B2B S>=6)",
        "8.78 (51 B2B S>=6)",
        "8.97 (121 FP2×IMAD!)",
        "9.21 (68 FP2×IMAD)",
        "10.64 (18× split LDTM)",
        "11.15 (S10 even EX2, 2.04×!)",
        "12.64 (59.4% Smax)",
    ]
    y = np.arange(len(kernels))
    bars = ax1.barh(y, cy_ex2, height=0.62, color=kcols, edgecolor=BG, lw=0.8)
    ax1.axvline(5.46, color=EM_HI, linestyle=":", lw=1.1, alpha=0.8)
    for i, (b, v, nt) in enumerate(zip(bars, cy_ex2, notes)):
        ax1.text(v + 0.20, b.get_y() + b.get_height()/2, nt,
                 va="center", ha="left", fontsize=7.0,
                 fontweight="bold" if i in (0, 3, 6) else "normal",
                 color=EM_HI if i == 0 else ("#FCD34D" if i in (3, 4) else "#E2E8F0"))

    ax1.set_yticks(y); ax1.set_yticklabels(kernels, fontsize=7.1, fontweight="bold", color=INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 19.8)
    ax1.set_xlabel("Hardware Cycles per MUFU.EX2 in Softmax Burst (lower = better)")
    ax1.set_title("A. 36-Kernel B300 SASS Audit: EX2 Burst Efficiency", pad=40, fontsize=9.5)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: B300 vs SM120 SMSP Port Overlap Map (2-source RF-clean parity)
    pairs = [
        "IMAD | LOP3 (2-src)\n(Port A | B)",
        "IMAD | SHF (2-src)\n(Port A | B)",
        "FFMA2 | MUFU.EX2\n(B300 Softmax)",
        "FFMA2 × IMAD/HFMA2\n(B300 Serialization!)",
    ]
    y2 = np.arange(len(pairs))
    b300_vals = [0.94, 0.923, 1.85, 0.03]
    sm120_vals = [0.978, 0.978, 0.0, 0.0]

    h2 = 0.34
    ax2.barh(y2[:2] - h2/2, b300_vals[:2],  h2, color=EM_C, edgecolor=BG, lw=0.8, label="B300 (sm_103a)")
    ax2.barh(y2[:2] + h2/2, sm120_vals[:2], h2, color=RC_C, edgecolor=BG, lw=0.8, label="SM120 (2-src RF-clean)")
    ax2.barh(y2[2], b300_vals[2], height=0.52, color=S10_C, edgecolor=BG, lw=0.8, label="B300 FFMA2 Softmax (×)")
    ax2.barh(y2[3], b300_vals[3], height=0.52, color=CORAL, edgecolor=BG, lw=0.8, label="B300 0% Overlap Trap")

    ax2.text(0.97, y2[0] - h2/2, "0.94 (B300)", va="center", fontsize=7.2, fontweight="bold", color=EM_HI)
    ax2.text(1.01, y2[0] + h2/2, "0.98 SM120 (3-src = 0.66)", va="center", fontsize=7.0, color=MUTED)
    ax2.text(0.95, y2[1] - h2/2, "0.923 (B300)", va="center", fontsize=7.2, fontweight="bold", color=EM_HI)
    ax2.text(1.01, y2[1] + h2/2, "0.98 (SM120)", va="center", fontsize=7.0, color=MUTED)
    ax2.text(1.88, y2[2], "1.85× concurrent", va="center", fontsize=7.2, fontweight="bold", color="#7DD3FC")
    ax2.text(0.08, y2[3], "0% overlap (full stall · 121 hits in FlashMLA!)", va="center", fontsize=7.1, fontweight="bold", color="#FCA5A5")

    ax2.set_yticks(y2); ax2.set_yticklabels(pairs, fontsize=7.4, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 2.75)
    ax2.set_xlabel("Co-Issue Rate (insn/cy/SMSP) or Concurrent Speedup (×)")
    ax2.set_title("B. B300 vs SM120 SMSP Port Map & Serialization Trap", pad=40, fontsize=9.5)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.48, 1.135), ncol=2, fontsize=6.7)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_b300_sass_audit.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig13_mxe3m4_e0m3_qwen35():
    """Note #008 Figure 1: Full Qwen3.5-0.8B (186/186 Layers) Evaluation — MX-E3M4 & NVINT4 + H_16."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.45), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: 8-bit FP8 comparison (ΔPPL & Mean KL vs BF16, lower is better!)
    fmts8 = ["MXFP8\n(E4M3×E4M3)", "MIX-FP8\n(E3M4×E4M3)", "MX-E3M4\n(E3M4×E3M4)"]
    dppl8 = [0.0632, 0.0462, 0.0169]
    kl8   = [0.028567, 0.018620, 0.007837]
    x8 = np.arange(len(fmts8)); w8 = 0.34

    b_p = ax1.bar(x8 - w8/2, dppl8, w8, color=S10_C, edgecolor=BG, lw=0.8, label="ΔPPL vs BF16 (2.7060)")
    b_k = ax1.bar(x8 + w8/2, kl8,   w8, color=EM_C,  edgecolor=BG, lw=0.8, label="Mean Logit KL vs BF16")
    # Emphasize champion MX-E3M4 bars with bright emerald border
    b_p[2].set_edgecolor(EM_HI); b_p[2].set_linewidth(1.3)
    b_k[2].set_edgecolor("#ECFDF5"); b_k[2].set_linewidth(1.3)

    for i, b in enumerate(b_p):
        v = b.get_height()
        ax1.text(b.get_x() + b.get_width()/2, v + 0.0018, f"+{v:.4f}",
                 ha="center", va="bottom", fontsize=7.4, fontweight="bold" if i == 2 else "normal",
                 color=EM_HI if i == 2 else "#E2E8F0")
    for i, b in enumerate(b_k):
        v = b.get_height()
        ax1.text(b.get_x() + b.get_width()/2, v + 0.0018, f"{v:.4f}",
                 ha="center", va="bottom", fontsize=7.2, fontweight="bold" if i == 2 else "normal",
                 color=EM_HI if i == 2 else MUTED)

    ax1.annotate("B300 4096³ tcgen05 (100% PFLOPS):\n+6.02 dB SQNR (4.00× lower MSE, 0 NaN)\nQwen3.5: 3.74× lower ΔPPL · 3.65× lower KL!",
                 xy=(2.0, 0.024), xytext=(0.62, 0.056),
                 fontsize=7.0, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.30", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.12"))

    ax1.set_xticks(x8); ax1.set_xticklabels(fmts8, fontsize=7.8, fontweight="bold", color=INK)
    ax1.set_ylim(0, 0.080)
    ax1.set_ylabel("Degradation vs BF16 Reference (lower = better)")
    ax1.set_title("A. 8-Bit Qwen3.5-0.8B (186/186 Layers): Free FP9", pad=34, fontsize=9.5)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.105), ncol=2, fontsize=6.9)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: 4-bit W4A4 comparison (PPL & Mean KL, lower is better!)
    fmts4 = ["NVFP4+H₁₆\n(degraded!)", "NVINT4\n(unrot)", "NVFP4\n(unrot)", "Adaptive\n(kurt<2.5)", "NVINT4+H₁₆\n(E0M3×E0M3)"]
    ppl4  = [4.2811, 4.2640, 4.0115, 3.9772, 3.8471]
    kl4   = [0.439396, 0.450290, 0.382855, 0.373530, 0.330059]
    cols4 = [CORAL, RC_C, S9_C, S10_C, EM_C]
    x4 = np.arange(len(fmts4))

    bars4 = ax2.bar(x4, ppl4, width=0.56, color=cols4, edgecolor=BG, lw=0.8)
    for i, (b, p, k) in enumerate(zip(bars4, ppl4, kl4)):
        ax2.text(b.get_x() + b.get_width()/2, p + 0.025, f"{p:.4f}",
                 ha="center", va="bottom", fontsize=7.3, fontweight="bold",
                 color=EM_HI if i == 4 else ("#FCA5A5" if i == 0 else "#E2E8F0"))
        ax2.text(b.get_x() + b.get_width()/2, p - 0.14, f"KL {k:.3f}",
                 ha="center", va="center", fontsize=6.7, fontweight="bold",
                 color="#041A12" if i in (3, 4) else "#FFFFFF")

    ax2.annotate("186/186 W (+0.90 dB) & A (+1.66 dB) wins!\n-24.9% KL vs NVFP4+H₁₆ · Top-1 83.44%",
                 xy=(4, 3.91), xytext=(0.60, 4.45),
                 fontsize=7.1, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.12"))

    ax2.set_xticks(x4); ax2.set_xticklabels(fmts4, fontsize=7.1, fontweight="bold", color=INK)
    ax2.set_ylim(3.40, 4.64)
    ax2.set_ylabel("Full-Model Perplexity (lower = better; BF16 = 2.706)")
    ax2.set_title("B. 4-Bit W4A4 Qwen3.5-0.8B: H₁₆ Unlocks NVINT4", pad=26, fontsize=9.5)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_mxe3m4_e0m3_qwen35.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig14_b300_qfma4_w6a8():
    """Note #009 Figure 1: B300 QFMA4 3rd SMSP Pipe (167.7 TF) & 800-Step Eager 53M Pretraining (W6A8)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.45), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: B300 Non-TC Vector ALU Peak TFLOPS (148 SMs)
    ops = ["FFMA2\n(2×FP32)", "HFMA2\n(2×BF16)", "QADD4\n(4×FP8)", "QMUL4\n(4×FP8)", "QFMA4\n(0x27b)"]
    tfs = [74.16, 75.98, 94.43, 104.57, 167.70]
    cols = [RC_C, S9_C, S10_C, S10_C, EM_C]
    x = np.arange(len(ops))
    bars = ax1.bar(x, tfs, width=0.56, color=cols, edgecolor=BG, lw=0.8)
    bars[4].set_edgecolor(EM_HI); bars[4].set_linewidth(1.3)
    for i, (b, v) in enumerate(zip(bars, tfs)):
        ax1.text(b.get_x() + b.get_width()/2, v + 3.2, f"{v:.1f} TF",
                 ha="center", va="bottom", fontsize=7.6, fontweight="bold" if i >= 2 else "normal",
                 color=EM_HI if i == 4 else "#E2E8F0")
    ax1.annotate("3rd concurrent B300 SMSP pipe!\nQMUL4|FFMA2 89% · QADD4|FFMA2 90%\nQFMA4|FFMA2 57% · Q*|EX2 86–87%\nQ*|HFMA2 = 0% (full serialization!)",
                 xy=(4.0, 148), xytext=(0.08, 126),
                 fontsize=6.9, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.30", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.12"))
    ax1.set_xticks(x); ax1.set_xticklabels(ops, fontsize=7.4, fontweight="bold", color=INK)
    ax1.set_ylim(0, 196)
    ax1.set_ylabel("Peak Non-TC Vector ALU Throughput (TFLOPS)")
    ax1.set_title("A. B300 (148 SM) Hidden Vector FP8 Engine (0x27b–0x27d)", pad=22, fontsize=9.3)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: 800-Step 100% Eager 53M Transformer Pretraining Val Loss (13.11M Real Tokens)
    recipes = [
        "BF16\n(ref)",
        "W6A8\n(6b×8b!)",
        "NVINT4\n+H₁₆+.RS",
        "MXINT8\n(unrot)",
        "MX-E3M4\n(8b×8b)",
        "MXFP8\n(official)",
        "NVFP4\n+SR",
    ]
    vals = [4.3897, 4.3966, 4.4059, 4.4200, 4.4234, 4.4299, 4.4683]
    c2 = [RC_C, EM_C, S10_C, S10_C, S9_C, S9_C, CORAL]
    y = np.arange(len(recipes))
    b2 = ax2.barh(y, vals, height=0.58, color=c2, edgecolor=BG, lw=0.8)
    b2[1].set_edgecolor(EM_HI); b2[1].set_linewidth(1.3)
    ax2.axvline(4.3897, color="#7DD3FC", linestyle="--", lw=1.0, alpha=0.8)
    for i, v in enumerate(vals):
        dpct = (np.exp(v) / np.exp(4.3897) - 1.0) * 100.0
        tag = f"{v:.4f} ({dpct:+.2f}% PPL)" if i > 0 else f"{v:.4f} (BF16 ref)"
        ax2.text(v + 0.0025, y[i], tag, va="center", fontsize=7.0,
                 fontweight="bold" if i in (0, 1, 2) else "normal",
                 color=EM_HI if i == 1 else ("#FCA5A5" if i == 6 else "#E2E8F0"))
    ax2.set_yticks(y); ax2.set_yticklabels(recipes, fontsize=7.2, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(4.37, 4.535)
    ax2.set_xlabel("Held-Out Validation Loss @ Step 800 (lower = better)")
    ax2.set_title("B. 100% Eager 800-Step 53M Pretraining (13.11M Tokens)", pad=22, fontsize=9.3)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_b300_qfma4_w6a8.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig15_b300_cluster_gather4():
    """Note #009 Figure 2: B300 Cluster=2->4 Multicast Cliff & Fair TMA GATHER4 vs LDG+STS Crossover."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.45), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Cluster=1..16 TMA Multicast Effective SMEM vs Physical HBM3e
    cs = ["C=1", "C=2\n(TPC)", "C=4\n(GPC)", "C=8\n(GPC)", "C=16\n(GPC)"]
    eff  = [6556, 12197, 9280, 9536, 9536]
    phys = [6556, 6099, 2320, 1192, 596]
    x = np.arange(len(cs)); w = 0.36
    b1 = ax1.bar(x - w/2, eff,  w, color=EM_C, edgecolor=BG, lw=0.8, label="Effective SMEM Delivered (GB/s)")
    b2 = ax1.bar(x + w/2, phys, w, color=RC_C, edgecolor=BG, lw=0.8, label="Physical HBM3e Read (GB/s)")
    b1[1].set_edgecolor(EM_HI); b1[1].set_linewidth(1.3)
    ax1.axhline(9532, color=CORAL, linestyle="--", lw=1.1, label="GPC NoC Ceiling (66.2 GB/s/SM)")
    for i, v in enumerate(eff):
        ax1.text(x[i] - w/2, v + 220, f"{v:,}", ha="center", va="bottom", fontsize=6.9,
                 fontweight="bold" if i == 1 else "normal", color=EM_HI if i == 1 else "#E2E8F0")
    ax1.annotate("Intra-TPC sweet spot:\n12,197 GB/s multicast\n35.5 GB/s/SM DSMEM\n(-22% / -47% cliff at C>=4!)",
                 xy=(1 - w/2, 12197), xytext=(2.05, 11200),
                 fontsize=6.8, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=0.14"))
    ax1.set_xticks(x); ax1.set_xticklabels(cs, fontsize=7.4, fontweight="bold", color=INK)
    ax1.set_ylim(0, 14600)
    ax1.set_ylabel("Bandwidth (GB/s · 512 MiB Cold-L2)")
    ax1.set_title("A. B300 Cluster=2 to 4 TMA Multicast Cliff", pad=34, fontsize=9.3)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.125), ncol=2, fontsize=6.5)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: Fair Apples-to-Apples TMA GATHER4 vs LDG+STS (swizzled SMEM) vs LDG(reg)
    widths = ["128 B\n(HD=64)", "256 B\n(HD=128)", "512 B\n(MLA!)", "1024 B"]
    ldg_reg  = [3855.1, 4854.5, 5246.2, 6558.7]
    ldg_smem = [4098.0, 5702.7, 5698.8, 5962.1]
    tma_g4   = [2570.0, 4369.1, 5698.8, 5962.1]
    x2 = np.arange(len(widths)); w2 = 0.26
    ax2.bar(x2 - w2, ldg_reg,  w2, color=RC_C,  edgecolor=BG, lw=0.7, label="LDG.128/256 (reg only)")
    ax2.bar(x2,      ldg_smem, w2, color=S10_C, edgecolor=BG, lw=0.7, label="LDG+STS (swizzled SMEM)")
    g4b = ax2.bar(x2 + w2, tma_g4, w2, color=EM_C, edgecolor=BG, lw=0.7, label="TMA GATHER4 (4-st, L2_256B)")
    g4b[2].set_edgecolor(EM_HI); g4b[2].set_linewidth(1.3)
    g4b[3].set_edgecolor(EM_HI); g4b[3].set_linewidth(1.3)
    for i in range(len(widths)):
        ratio = tma_g4[i] / ldg_smem[i]
        ax2.text(x2[i] + w2, tma_g4[i] + 130, f"{ratio:.2f}×", ha="center", va="bottom",
                 fontsize=7.0, fontweight="bold", color=EM_HI if ratio >= 0.99 else "#FCA5A5")
    ax2.annotate("MLA 512B crossover!\n1.000× vs LDG+STS (5,699 GB/s)\n1.086× vs LDG(reg) @ 0% SM warp!",
                 xy=(2 + w2, 5760), xytext=(0.18, 6080),
                 fontsize=6.8, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.10"))
    ax2.set_xticks(x2); ax2.set_xticklabels(widths, fontsize=7.4, fontweight="bold", color=INK)
    ax2.set_ylim(0, 7450)
    ax2.set_ylabel("Random KV Gather Bandwidth (GB/s · 256 MiB)")
    ax2.set_title("B. Fair B300 TMA GATHER4 vs LDG+STS Crossover", pad=34, fontsize=9.3)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.125), ncol=2, fontsize=6.4)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_b300_cluster_gather4.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig16_sm120_mxint8_qwen():
    """Note #010 Figure 1: SM120 MXINT8 (0x47e) Qwen3.5-0.8B Accuracy & Fair F2FP.S2_6 Rc vs PTX 9.1."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.45), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Full Qwen3.5-0.8B (186L, 8192 tok) ΔPPL vs BF16 (2.8635)
    fmts = ["MXINT8+H₃₂\n(0x47e!)", "MXINT8\n(unrot)", "MX-E3M4\n(E3M4×E3M4)", "W6A8\n(E2M3×E3M4)", "MXFP8\n(official)", "MXFP6-E2M3\n(6b×6b)"]
    dppl = [0.0089, 0.0177, 0.0196, 0.0527, 0.0691, 0.1198]
    cols = [EM_C, S10_C, S10_C, S9_C, RC_C, CORAL]
    y = np.arange(len(fmts))
    bars = ax1.barh(y, dppl, height=0.58, color=cols, edgecolor=BG, lw=0.8)
    bars[0].set_edgecolor(EM_HI); bars[0].set_linewidth(1.3)
    ax1.axvline(0.0691, color=CORAL, linestyle="--", lw=1.0, alpha=0.8)
    for i, v in enumerate(dppl):
        extra = " (7.76× lower vs MXFP8!)" if i == 0 else (" (-23.7% @ -24% VRAM)" if i == 3 else "")
        ax1.text(v + 0.002, y[i], f"+{v:.4f}{extra}", va="center", fontsize=7.0,
                 fontweight="bold" if i in (0, 1, 3) else "normal",
                 color=EM_HI if i == 0 else "#E2E8F0")
    ax1.set_yticks(y); ax1.set_yticklabels(fmts, fontsize=7.2, fontweight="bold", color=INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 0.155)
    ax1.set_xlabel("ΔPPL vs BF16 Reference (2.8635 · lower = better)")
    ax1.set_title("A. Qwen3.5-0.8B (186L): SM120 0x47e @ 1,074 TF", pad=22, fontsize=9.3)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: Fair 188-SM RTX PRO 6000 Quantizer ALU Throughput (Tvals/s)
    impls = ["Naive SW\n(FMUL+F2I\n+CLAMP+OR)", "Official PTX 9.1\n(4×FMUL+2×s2f6x2\nimm=1.0+OR)", "HW 0x23e Rc\n(2×F2FP.S2_6\nfused /UE8M0!)"]
    tvals = [8.04, 18.79, 28.58]
    c2 = [RC_C, S10_C, EM_C]
    x2 = np.arange(len(impls))
    b2 = ax2.bar(x2, tvals, width=0.52, color=c2, edgecolor=BG, lw=0.8)
    b2[2].set_edgecolor(EM_HI); b2[2].set_linewidth(1.3)
    labels = ["8.04 Tvals/s\n(1.00×)", "18.79 Tvals/s\n(2.34× vs SW)", "28.58 Tvals/s\n(1.52× vs PTX 9.1!\n3.56× vs SW)"]
    for i, (b, v, lb) in enumerate(zip(b2, tvals, labels)):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.7, lb, ha="center", va="bottom", fontsize=7.2,
                 fontweight="bold" if i == 2 else "normal", color=EM_HI if i == 2 else "#E2E8F0")
    ax2.annotate("PTX 9.1 hardcodes imm=0x7F7F (1.0)!\nRegister Rc unlocks dual UE8M0 /scale\n+ 0-insn 4-scale pipeline (0/65k diffs)",
                 xy=(2, 24.5), xytext=(0.05, 25.0),
                 fontsize=6.8, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.10"))
    ax2.set_xticks(x2); ax2.set_xticklabels(impls, fontsize=7.2, fontweight="bold", color=INK)
    ax2.set_ylim(0, 36.5)
    ax2.set_ylabel("188-SM Quantization Throughput (Tvals/s)")
    ax2.set_title("B. SM120 F2FP.SATFINITE.S2_6 Rc vs Official PTX 9.1", pad=22, fontsize=9.3)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_sm120_mxint8_qwen.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig17_sm120_e5m2_dcc_p2p():
    """Note #010 Figure 2: Real E2E SM120 Zero-Plane E5M2 6+2 Kernel & Multi-Width ROP DCC Modes."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.45), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Real E2E E5M2 6+2 Bit-Exact Unpack Bandwidth on SM120 (256 MiB Cold-L2)
    cats = ["RAW E5M2\n(1.90 TB/s)", "ZP-NOCMP 6+2\n(unpack ALU)", "ZP-COMP 6+2\n(LLM Weights)", "ZP-COMP 6+2\n(KV N(0,0.7))"]
    bws  = [1899.6, 1846.1, 2221.6, 2221.6]
    cols = [RC_C, S9_C, EM_C, EM_C]
    x = np.arange(len(cats))
    bars = ax1.bar(x, bws, width=0.52, color=cols, edgecolor=BG, lw=0.8)
    bars[2].set_edgecolor(EM_HI); bars[2].set_linewidth(1.3)
    bars[3].set_edgecolor(EM_HI); bars[3].set_linewidth(1.3)
    ax1.axhline(1940, color=CORAL, linestyle="--", lw=1.1, label="Physical GDDR7 Wall (~1,940 GB/s)")
    tags = ["1,900\n(1.00×)", "1,846\n(-2.8% ALU)", "2,222\n(1.169×!)", "2,222\n(1.169×!)"]
    for i, (b, v, tg) in enumerate(zip(bars, bws, tags)):
        if i <= 1:
            ax1.text(b.get_x() + b.get_width()/2, v - 190, tg, ha="center", va="center",
                     fontsize=7.3, fontweight="bold", color="#FFFFFF")
        else:
            ax1.text(b.get_x() + b.get_width()/2, v + 45, tg, ha="center", va="bottom",
                     fontsize=7.3, fontweight="bold", color=EM_HI)
    ax1.set_xticks(x); ax1.set_xticklabels(cats, fontsize=7.2, fontweight="bold", color=INK)
    ax1.set_ylim(0, 2650)
    ax1.set_ylabel("Measured E2E Bandwidth (GB/s · 0/524k bit diffs)")
    ax1.set_title("A. Real E2E Zero-Plane E5M2 FP8 (6+2) on SM120", pad=28, fontsize=9.3)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=1, fontsize=6.9)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: Forensic 128B L2-ROP Multi-Width DCC True phys_frac (lower = better compression!)
    modes = [
        "All-Zero (Tier 0)",
        "u32 range <= 31 (4:1)",
        "16B Repeat (4:1)",
        "BF16 12+4 hi4",
        "BF16 11+5 hi5 (Tier 1)",
        "u32 range <= 4095 (2:1)",
        "u16 range <= 63 (2:1)",
        "32B Repeat (cliff!)",
    ]
    pfs = [0.000, 0.272, 0.273, 0.035, 0.272, 0.510, 0.525, 1.000]
    c2 = [EM_C, S10_C, S10_C, EM_C, S9_C, S9_C, S9_C, CORAL]
    y = np.arange(len(modes))
    b2 = ax2.barh(y, pfs, height=0.58, color=c2, edgecolor=BG, lw=0.8)
    for i, pf in enumerate(pfs):
        lbl = f"{pf:.3f} (Zero-Clear)" if pf < 0.05 else f"{pf:.3f}"
        ax2.text(pf + 0.02, y[i], lbl, va="center", fontsize=7.0,
                 fontweight="bold" if i in (0, 3, 7) else "normal",
                 color=EM_HI if i in (0, 3) else ("#FCA5A5" if i == 7 else "#E2E8F0"))
    ax2.set_yticks(y); ax2.set_yticklabels(modes, fontsize=7.1, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 1.32)
    ax2.set_xlabel("Measured Physical DRAM Traffic Fraction (phys_frac · lower = better)")
    ax2.set_title("B. SM120 128B Multi-Width ROP DCC Forensic Map", pad=22, fontsize=9.3)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.8)
    fig.savefig(f"{OUT}/fig_sm120_e5m2_dcc_p2p.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig18_b300_rf_tmem_smem():
    """Note #011 Figure 1: B300 FFMA2 RF-Port Wall (3.00->2.125->2.00 cy) & Equal-16KB TMEM/SMEM Physics."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.65), dpi=300, gridspec_kw={"width_ratios": [1.0, 1.18]})
    fig.patch.set_facecolor(BG)

    # Panel A: B300 FFMA2 effective cycles/insn/SMSP (2w/SP ÷ 2, stall=1, non-clobbered)
    variants = [
        "RRR DIFF%8\nreuse=none",
        "RRR SAME%8\nreuse=none",
        "RRR .reuse\nyield=0!",
        "RRR 1×.reuse\nyield=1",
        "R_R_UR_R\n(Rb=UR!)",
    ]
    cy_smsp = [3.00, 3.00, 3.00, 2.125, 2.00]
    w4_lbl  = ["12.07 cy", "12.00 cy", "12.00 cy", "8.53 cy\n(+41.2%)", "8.02 cy\n(+50.5%!)"]
    cols    = [RC_C, RC_C, CORAL, S10_C, EM_C]
    x = np.arange(len(variants))
    bars = ax1.bar(x, cy_smsp, width=0.56, color=cols, edgecolor=BG, lw=0.8)
    bars[4].set_edgecolor(EM_HI); bars[4].set_linewidth(1.4)

    ax1.axhline(2.00, color=EM_HI, linestyle="--", lw=1.0, alpha=0.85, label="FP32×2 ALU floor (2.00 cy)")
    ax1.axhline(3.00, color=AMBER, linestyle=":",  lw=1.0, alpha=0.85, label="RF 1-pair/cy wall (3.00 cy)")

    for i, (b, v, lb) in enumerate(zip(bars, cy_smsp, w4_lbl)):
        top_txt = f"{v:.3f} cy" if v == 2.125 else f"{v:.2f} cy"
        ax1.text(b.get_x() + b.get_width()/2, v + 0.08, top_txt,
                 ha="center", va="bottom", fontsize=7.5, fontweight="bold",
                 color=EM_HI if i == 4 else ("#FCA5A5" if i == 2 else "#E2E8F0"))
        ax1.text(b.get_x() + b.get_width()/2, v * 0.48, f"4w/SP:\n{lb}",
                 ha="center", va="center", fontsize=6.5, fontweight="bold",
                 color="#FFFFFF" if i != 4 else "#041F15")

    ax1.annotate("yield=0 nullifies .reuse 100%!\nUR beats .reuse +6.4% (0 refill)",
                 xy=(4.0, 2.34), xytext=(1.50, 3.38),
                 fontsize=6.8, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.16"))

    ax1.set_xticks(x); ax1.set_xticklabels(variants, fontsize=7.0, fontweight="bold", color=INK)
    ax1.set_ylim(0, 3.92)
    ax1.set_ylabel("Cycles / FFMA2 / SMSP (lower = faster)")
    ax1.set_title("A. B300 FFMA2 6-Read RF Port Wall (0 Bank Penalty)", pad=28, fontsize=9.2)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.11), ncol=2, fontsize=6.6)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: Equal-16KB TMEM Port Bandwidth & Clean Zero-Atomic SMEM Retention (B/cy/SM)
    labels = [
        "STTM.32x32b.x32\n(16 KB/it)",
        "LDTM.32x32b.x32\n(16 KB/it)",
        "STTM.16x256b.x8\n(16 KB/it!)",
        "LDTM.16x256b.x8\n(16 KB/it!)",
        "tcgen05.cp\n128x256b",
        "LDS.128 + MMA\n(M128×N256)",
        "LDS.128 + MMA\n(M128×N128)",
        "STS.128 + MMA\n(M128×N256)",
    ]
    bws = [800.4, 607.9, 247.4, 218.6, 53.7, 220.5, 199.9, 107.7]
    c2  = [EM_C, S10_C, CORAL, CORAL, AMBER, EM_HI, S9_C, INDIGO]
    y   = np.arange(len(labels))
    b2  = ax2.barh(y, bws, height=0.62, color=c2, edgecolor=BG, lw=0.8)
    b2[0].set_edgecolor(EM_HI); b2[0].set_linewidth(1.3)

    tags = [
        "800.4 B/cy (1.00× · +1.7% MMA)",
        "607.9 B/cy (1.00× · +2.1% MMA)",
        "247.4 B/cy (3.24× cliff!)",
        "218.6 B/cy (2.78× cliff!)",
        "53.7 B/cy (+37.2% MMA stall!)",
        "220.5 B/cy (96.3% of 229 · +0% MMA)",
        "199.9 B/cy (87.3% of 229 · +0% MMA)",
        "107.7 B/cy (99.6% of 108 · +0% MMA)",
    ]
    for i, (v, tg) in enumerate(zip(bws, tags)):
        ax2.text(v + 14, y[i], tg, va="center", fontsize=6.7,
                 fontweight="bold" if i in (0, 2, 3, 4, 5) else "normal",
                 color=EM_HI if i in (0, 5) else ("#FCA5A5" if i in (2, 3) else ("#FCD34D" if i == 4 else "#E2E8F0")))

    ax2.axhline(4.5, color=MUTED, linestyle="--", lw=0.9, alpha=0.75)
    ax2.text(1190, 4.35, "Above: TMEM ports (148 SMs)", ha="right", va="bottom", fontsize=6.5, color=MUTED, style="italic")
    ax2.text(1190, 4.65, "Below: Clean zero-atomic SMEM + MMA", ha="right", va="top", fontsize=6.5, color=EM_HI, style="italic")

    ax2.set_yticks(y); ax2.set_yticklabels(labels, fontsize=6.9, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 1210)
    ax2.set_xlabel("Measured Per-SM Bandwidth (B/cy/SM · SASS-verified, 0 DCE)")
    ax2.set_title("B. B300 TMEM 16x256b Cliff & Clean Zero-Atomic SMEM", pad=22, fontsize=9.2)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_rf_tmem_smem.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig19_b300_dualdie_host_tma():
    """Note #011 Figure 2: B300 Symmetric Dual-Die L2 (16.37 TB/s) & SM120 Host TMA / UBLKRED + Clock Ramp."""
    fig = plt.figure(figsize=(11.4, 4.75), dpi=300)
    fig.patch.set_facecolor(BG)
    gs = fig.add_gridspec(2, 2, width_ratios=[1.22, 1.0], height_ratios=[1.0, 1.05], wspace=0.28, hspace=0.46)
    ax1 = fig.add_subplot(gs[:, 0])
    ax2 = fig.add_subplot(gs[0, 1])
    ax3 = fig.add_subplot(gs[1, 1])

    # Panel A: B300 Symmetric Equal-Block L2 & NV-HBI Bandwidth (N=512 1-KiB sub-blks, exact 4 CTA/SM)
    pats = [
        "ALL (148 SM) -> 50/50 BOTH",
        "ALL (148 SM) -> Die0 ONLY",
        "ALL (148 SM) -> Die1 ONLY",
        "Die0 (76 SM) -> 50/50 BOTH",
        "Die1 (72 SM) -> 50/50 BOTH",
        "Die0 (76 SM) -> Die0 LOCAL",
        "Die0 (76 SM) -> Die1 NV-HBI",
        "Die1 (72 SM) -> Die1 LOCAL",
        "Die1 (72 SM) -> Die0 NV-HBI",
    ]
    gbs = [16373.6, 11037.6, 10373.6, 8930.1, 8635.2, 5400.3, 5371.3, 5086.6, 4972.5]
    per = ["110.6/SM", "74.6/SM", "70.1/SM", "117.5/SM (+65%)", "119.9/SM (+70%)",
           "71.1/SM", "70.7/SM (99%)", "70.6/SM", "69.1/SM (98%)"]
    cols = [EM_C, CORAL, CORAL, S10_C, S10_C, S9_C, INDIGO, S9_C, INDIGO]
    y = np.arange(len(pats))
    bars = ax1.barh(y, [g/1000.0 for g in gbs], height=0.64, color=cols, edgecolor=BG, lw=0.8)
    bars[0].set_edgecolor(EM_HI); bars[0].set_linewidth(1.4)

    for i, (g, p) in enumerate(zip(gbs, per)):
        ax1.text(g/1000.0 + 0.25, y[i], f"{g/1000.0:.2f} TB/s ({p})", va="center", fontsize=6.6,
                 fontweight="bold" if i in (0, 3, 4) else "normal",
                 color=EM_HI if i == 0 else ("#FCA5A5" if i in (1, 2) else "#E2E8F0"))

    ax1.text(14.0, 6.75, "cuGreenCtxCreate (CUDA 13.3):\n0/3 flags isolate Die0 vs Die1!\n0x0 / 0x1 / 0x2 all mix dies\n(closest: 0x2 P1 = D0:38, D1:2)",
             fontsize=6.4, fontweight="bold", color="#FCA5A5", va="center",
             bbox=dict(boxstyle="round,pad=0.30", facecolor="#220A0A", edgecolor=CORAL, lw=0.9))

    ax1.set_yticks(y); ax1.set_yticklabels(pats, fontsize=6.85, fontweight="bold", color=INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 24.5)
    ax1.set_xlabel("Aggregate L2 Bandwidth (TB/s · 0.5 MiB L2-resident, exact 4 CTA/SM)")
    ax1.set_title("A. B300 Dual-Die Symmetric L2 & NV-HBI (4 KiB PA Homing)", pad=12, fontsize=9.2)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B (top right): SM120 PCIe Gen5 Host-RAM TMA & P2P UBLKRED (64 MiB)
    p_lbl = ["Host->GPU CE\n(Memcpy)", "Host->GPU TMA\n(1 thd/CTA)", "P2P TMA Push\n(GPU<->GPU)", "P2P UBLKRED\n(BF16 reduce)"]
    p_bw  = [57.05, 52.23, 51.20, 22.20]
    p_col = [RC_C, EM_C, S10_C, AMBER]
    y2 = np.arange(len(p_lbl))
    b2 = ax2.barh(y2, p_bw, height=0.60, color=p_col, edgecolor=BG, lw=0.8)
    b2[1].set_edgecolor(EM_HI); b2[1].set_linewidth(1.3)
    p_txt = ["57.1 GB/s (CE ref)", "52.2 GB/s (92% CE!)", "51.2 GB/s (0 staging)", "22.2 GB/s (+Host exact)"]
    for i, (v, t) in enumerate(zip(p_bw, p_txt)):
        ax2.text(v + 1.0, y2[i], t, va="center", fontsize=6.7,
                 fontweight="bold" if i in (1, 3) else "normal",
                 color=EM_HI if i == 1 else ("#FCD34D" if i == 3 else "#E2E8F0"))
    ax2.set_yticks(y2); ax2.set_yticklabels(p_lbl, fontsize=6.7, fontweight="bold", color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 88)
    ax2.set_xlabel("PCIe Gen5 Bandwidth (GB/s · 64 MiB)", fontsize=7.8)
    ax2.set_title("B. SM120 Native Host-RAM TMA & P2P UBLKRED", pad=8, fontsize=8.9)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    # Panel C (bottom right): Sub-ms Cold-Launch Clock Oscilloscope (% of peak boost clock)
    t_b300 = [1.3, 2.7, 4.1, 6.8, 13.6, 27.2, 53.8, 106.8, 159.6, 212.6]
    c_b300 = [1860.1/1920*100, 1830.7/1920*100, 1874.3/1920*100, 1874.3/1920*100,
              1874.3/1920*100, 1830.7/1920*100, 100.0, 1874.3/1920*100, 100.0, 100.0]
    t_sm12 = [1.8, 3.5, 5.2, 8.4, 16.3, 32.1, 62.0, 120.7, 177.5, 234.0]
    c_sm12 = [2435.2/2920.5*100, 2426.3/2920.5*100, 2424.5/2920.5*100, 2570.0/2920.5*100,
              2622.4/2920.5*100, 2570.0/2920.5*100, 2793.5/2920.5*100, 2855.6/2920.5*100, 100.0, 100.0]

    ax3.plot(t_b300, c_b300, "-o", color=EM_HI, lw=1.8, ms=3.5, label="B300 SXM6 (182 W hot VRM: 1.3 us -> 1,860 MHz)")
    ax3.plot(t_sm12, c_sm12, "-s", color=CORAL, lw=1.8, ms=3.5, label="SM120 PRO 6000 (14 W idle: 175 us ramp, -17%!)")
    ax3.axhline(100.0, color=MUTED, linestyle=":", lw=0.9)
    ax3.annotate("2,424 MHz\n(-17% tax)", xy=(5.2, 83.0), xytext=(36, 80.5),
                 fontsize=6.5, fontweight="bold", color="#FCA5A5",
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=0.9))
    ax3.annotate("175 us -> 2,920 MHz", xy=(177.5, 100.0), xytext=(116, 90.0),
                 fontsize=6.5, fontweight="bold", color="#FCA5A5",
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=0.9))

    ax3.set_xlim(0, 245); ax3.set_ylim(77, 105)
    ax3.set_xlabel("Time Since Cold Kernel Launch (µs · %clock64/%globaltimer)", fontsize=7.8)
    ax3.set_ylabel("% Boost Clock", fontsize=7.8)
    ax3.set_title("C. Cold-Launch Clock Oscilloscope (B300 vs SM120)", pad=8, fontsize=8.9)
    ax3.grid(True, linestyle="--", color=GRID); ax3.set_axisbelow(True)
    ax3.spines["top"].set_visible(False); ax3.spines["right"].set_visible(False)
    leg3 = ax3.legend(loc="lower right", fontsize=5.9)
    for t in leg3.get_texts(): t.set_color("#D4D4DC")

    fig.savefig(f"{OUT}/fig_b300_dualdie_host_tma.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig20_b300_power_wall_formats():
    """Note #012 Figure 1: Apples-to-Apples B300 1100W Format Wall (cuBLASLt + tcgen05) & HBM3e Power Split."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.75), dpi=300, gridspec_kw={"width_ratios": [1.48, 0.92]})
    fig.patch.set_facecolor(BG)

    # Panel A: Apples-to-Apples B300 1100W Sustained Throughput (PFLOPS)
    fmts = [
        "cuBLASLt BF16\n(8-copy HBM · 1177 MHz)",
        "cuBLASLt FP8 E4M3\n(8-copy HBM · 1125 MHz)",
        "cuBLASLt NVFP4\n(8-copy HBM · 1327 MHz)",
        "SMEM BF16 K16\n(tcgen05 · 1544 MHz)",
        "SMEM MXFP8 K32\n(tcgen05 · 1512 MHz)",
        "SMEM W6A8 K32\n(E2M3×E3M4 · 1520 MHz)",
        "SMEM NVFP4 K64\n(tcgen05 · 1815 MHz)",
        "SMEM NVINT4 K64\n(E0M3 · 1825 MHz)",
        "SMEM 2:4 SP NVINT4\n(K128 · 1883 MHz)",
    ]
    pfs  = [1.368, 2.610, 6.673, 1.872, 3.667, 3.685, 8.801, 8.852, 14.614]
    cols = [RC_C, S9_C, EM_C, RC_C, S9_C, S10_C, EM_C, EM_C, EM_HI]
    tags = [
        "1.368 PF (1.00×)",
        "2.610 PF (1.91×)",
        "6.673 PF (4.88× BF16 · 2.56× FP8!)",
        "1.872 PF (1.00×)",
        "3.667 PF (1.96×)",
        "3.685 PF (beats FP8!)",
        "8.801 PF (4.70× · 2.40× FP8)",
        "8.852 PF (4.73× · 2.41× FP8)",
        "14.614 PF (7.81× · 98.8% peak!)",
    ]
    y = np.arange(len(fmts))
    bars = ax1.barh(y, pfs, height=0.64, color=cols, edgecolor=BG, lw=0.8)
    bars[2].set_edgecolor(EM_HI); bars[2].set_linewidth(1.4)
    bars[8].set_edgecolor("#A7F3D0"); bars[8].set_linewidth(1.4)

    for i, (v, tg) in enumerate(zip(pfs, tags)):
        ax1.text(v + 0.22, y[i], tg, va="center", fontsize=6.65,
                 fontweight="bold" if i in (2, 7, 8) else "normal",
                 color=EM_HI if i in (2, 7, 8) else "#E2E8F0")

    ax1.axhline(2.5, color=MUTED, linestyle="--", lw=0.9, alpha=0.8)
    ax1.text(22.2, 2.35, "Above: Full-HBM 8-copy cuBLASLt 8192³ (3.0 GiB)", ha="right", va="bottom", fontsize=6.3, color=MUTED, style="italic")
    ax1.text(22.2, 2.65, "Below: Same-harness SMEM-only tcgen05 (REAL_RAND)", ha="right", va="top", fontsize=6.3, color=EM_HI, style="italic")

    ax1.set_yticks(y); ax1.set_yticklabels(fmts, fontsize=6.7, fontweight="bold", color=INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 22.6)
    ax1.set_xlabel("Sustained Real-Data Throughput at 1100 W TDP (PFLOPS)")
    ax1.set_title("A. Apples-to-Apples B300 1100 W Format Power Wall", pad=16, fontsize=9.2)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: Direct NVML B300 HBM3e Memory Rail Power Split (comp=0 vs COMP_GENERIC=1)
    modes = [
        "Raw LDG.256 .cs\n(comp=0)\n7.34 TB/s",
        "COMP=1 Tier-1\n(4:1 non-zero)\n16.27 TB/s",
        "COMP=1 Tier-0\n(Zero-Clear)\n19.72 TB/s",
    ]
    hbm_w = [233.6, 171.3, 47.3]
    c2    = [CORAL, AMBER, EM_C]
    x2    = np.arange(len(modes))
    b2    = ax2.bar(x2, hbm_w, width=0.52, color=c2, edgecolor=BG, lw=0.9)
    b2[2].set_edgecolor(EM_HI); b2[2].set_linewidth(1.4)

    ax2.axhline(38.0, color=MUTED, linestyle="--", lw=1.0, label="Idle HBM3e floor (~38 W)")

    lbls = ["233.6 W\n(32.3% of 722 W)", "171.3 W\n(-62.3 W)", "47.3 W\n(-186.3 W!\n4.94× lower)"]
    for i, (b, v, lb) in enumerate(zip(b2, hbm_w, lbls)):
        ax2.text(b.get_x() + b.get_width()/2, v + 5.5, lb, ha="center", va="bottom",
                 fontsize=7.0, fontweight="bold",
                 color="#FCA5A5" if i == 0 else ("#FCD34D" if i == 1 else EM_HI))

    ax2.annotate("BF16 Zero-Plane 12+4\n(25% hi4 plane) returns\n~45–50 W to SM boost!",
                 xy=(2.0, 92), xytext=(0.68, 226),
                 fontsize=6.7, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=1.0, connectionstyle="arc3,rad=-0.16"))

    ax2.set_xticks(x2); ax2.set_xticklabels(modes, fontsize=6.9, fontweight="bold", color=INK)
    ax2.set_ylim(0, 298)
    ax2.set_ylabel("Direct NVML HBM3e Rail Power (W)")
    ax2.set_title("B. B300 HBM3e Power Split (COMP_GENERIC=1)", pad=24, fontsize=9.2)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.095), ncol=1, fontsize=6.6)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_power_wall_formats.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig21_bf13_bf12_e2e():
    """Note #012 Figure 2: Clean Interleaved W-ONLY BF13/BF12 GEMM + Dense 8B E2E Prefill & KL Pareto."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.6), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Clean Interleaved Throughput Gains (% vs BF16 Full, overflow-safe RNE)
    cats = ["W-ONLY BF13\n(0 runtime)", "W-ONLY BF12\n(0 runtime)", "BF13 A+W", "BF12 A+W"]
    b300_g = [7.41, 9.85, 10.45, 14.22]
    sm12_g = [4.56, 5.52,  9.78, 11.12]
    e2e_8b = [3.29, 4.47,  0.00,  0.00]  # Only W-ONLY tested E2E (0 runtime overhead)

    x = np.arange(len(cats)); w = 0.26
    r1 = ax1.bar(x - w, b300_g, w, color=EM_C,  edgecolor=BG, lw=0.8, label="B300 1100W cuBLASLt (8-copy)")
    r2 = ax1.bar(x,     sm12_g, w, color=S10_C, edgecolor=BG, lw=0.8, label="SM120 400W cuBLASLt (4-copy)")
    r3 = ax1.bar(x[:2] + w, e2e_8b[:2], w, color=AMBER, edgecolor=BG, lw=0.8, label="SM120 Dense 8B E2E Prefill (5/5)")

    for b, v in zip(r1, b300_g):
        ax1.text(b.get_x() + b.get_width()/2, v + 0.35, f"+{v:.2f}%", ha="center", va="bottom",
                 fontsize=6.8, fontweight="bold", color=EM_HI)
    for b, v in zip(r2, sm12_g):
        ax1.text(b.get_x() + b.get_width()/2, v + 0.35, f"+{v:.2f}%", ha="center", va="bottom",
                 fontsize=6.7, color="#BAE6FD")
    for b, v in zip(r3, e2e_8b[:2]):
        ax1.text(b.get_x() + b.get_width()/2, v + 0.35, f"+{v:.2f}%", ha="center", va="bottom",
                 fontsize=6.8, fontweight="bold", color="#FCD34D")

    ax1.annotate("Dense 8B E2E retains 72-81% of\npure GEMM gain (5/5 rounds)!\nHonest bounds:\n- Hybrid 0.8B DeltaNet: +0.52/+0.55%\n- Decode M<=8: ~0% (use Zero-Plane)",
                 xy=(1 + w, 5.45), xytext=(-0.38, 12.6),
                 fontsize=6.3, fontweight="bold", color="#FCD34D",
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#1F1707", edgecolor=AMBER, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.0, connectionstyle="arc3,rad=-0.36"))

    ax1.set_xticks(x); ax1.set_xticklabels(cats, fontsize=7.2, fontweight="bold", color=INK)
    ax1.set_ylim(0, 18.8)
    ax1.set_ylabel("Speedup Over Unmodified BF16 (%)")
    ax1.set_title("A. Clean Interleaved BF13/BF12 GEMM & 8B E2E Prefill", pad=32, fontsize=9.1)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.135), ncol=2, fontsize=6.4)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: 17,374-Token Quality (KL Divergence) vs B300 1100W GEMM Speedup Pareto
    pts = [
        ("BF16 Full\n(ref)", 0.000000, 0.00, RC_C,   (0.0007,  0.55)),
        ("W-ONLY BF13\n(ΔPPL -0.03%)", 0.002364, 7.41, EM_C,  (0.0008, -1.65)),
        ("BF13 A+W\n(ΔPPL +0.20%)", 0.003929, 10.45, S10_C,  (-0.0032, 1.35)),
        ("W-ONLY BF12\n(ΔPPL -0.23%)", 0.006527, 9.85, EM_HI, (0.0007, -1.65)),
        ("BF12 A+W\n(ΔPPL +0.17%)", 0.012492, 14.22, S9_C,   (-0.0046, 0.65)),
    ]
    # Pareto frontier line (W-ONLY BF13 -> BF13 A+W -> BF12 A+W)
    px = [0.000000, 0.002364, 0.003929, 0.012492]
    py = [0.00, 7.41, 10.45, 14.22]
    ax2.plot(px, py, "--", color=EM_C, lw=1.2, alpha=0.65, label="Pareto frontier (0 kernel edits)")
    ax2.axvline(0.013131, color=CORAL, linestyle=":", lw=1.2, label="MXFP8 E4M3 KL ref (0.0131, w/ scales)")

    for name, kl, spd, col, (dx, dy) in pts:
        ms = 115 if "W-ONLY" in name else 72
        mk = "*" if "W-ONLY" in name else "o"
        ax2.scatter([kl], [spd], s=ms, marker=mk, color=col, edgecolor="#FFFFFF", linewidth=0.8, zorder=5)
        ax2.text(kl + dx, spd + dy, f"{name}\nKL={kl:.4f} · +{spd:.2f}%",
                 fontsize=6.5, fontweight="bold" if "W-ONLY" in name else "normal",
                 color=EM_HI if "W-ONLY" in name else "#E2E8F0")

    ax2.annotate("W-ONLY BF11 cliff:\nKL = 0.0249 (+2.04% ΔPPL)\n-> stop at BF12/BF13!",
                 xy=(0.0131, 4.0), xytext=(0.0085, 2.2),
                 fontsize=6.5, fontweight="bold", color="#FCA5A5",
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#220A0A", edgecolor=CORAL, lw=0.9))

    ax2.set_xlim(-0.0008, 0.0168)
    ax2.set_ylim(-0.6, 17.5)
    ax2.set_xlabel("KL Divergence vs BF16 (17,374 tokens, 186 layers · lower = better)")
    ax2.set_ylabel("B300 1100 W cuBLASLt Speedup (%)")
    ax2.set_title("B. Offline RNE Quality vs Speedup Pareto (Zero Scales)", pad=32, fontsize=9.1)
    ax2.grid(True, linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.135), ncol=1, fontsize=6.5)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.7)
    fig.savefig(f"{OUT}/fig_bf13_bf12_e2e.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig22_b300_port_b_and_entropy():
    """Note #013 Figure 1: Raw tcgen05 Port-B Asymmetry + BF16 50%-Zero Exponent-Toggle Anomaly."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Raw Symmetric M128xN128 tcgen05.mma (Zero cuBLAS, Zero HBM)
    fmts = ["BF16\n(K=16)", "MXFP8\n(K=32)", "NVFP4\n(K=64)", "NVINT4\n(K=64)"]
    rand_pf  = [1.842, 3.393, 8.434, 8.737]
    constA_p = [1.864, 3.534, 8.652, 8.887]
    constB_p = [2.309, 4.617, 9.236, 9.234]
    gainA = [(a / r - 1) * 100 for a, r in zip(constA_p, rand_pf)]
    gainB = [(b / r - 1) * 100 for b, r in zip(constB_p, rand_pf)]

    x = np.arange(len(fmts)); w = 0.32
    bA = ax1.bar(x - w/2, gainA, w, color=S9_C,  edgecolor=BG, lw=0.8, label="Freeze Port A (M-stationary: 1×/64 cy)")
    bB = ax1.bar(x + w/2, gainB, w, color=EM_C,  edgecolor=BG, lw=0.8, label="Freeze Port B (Streaming: 64× broadcast!)")

    for b, g, pf in zip(bA, gainA, constA_p):
        ax1.text(b.get_x() + b.get_width()/2, g + 0.8, f"+{g:.1f}%\n({pf:.2f} PF)",
                 ha="center", va="bottom", fontsize=6.4, color="#93C5FD")
    b_notes = ["+25.4%\n2.31 PF\n(2032 MHz)", "+36.1%\n4.62 PF\n(2032 MHz)", "+9.5%\n9.24 PF\n(980 W cap!)", "+5.7%\n9.23 PF\n(921 W cap!)"]
    for b, g, lbl in zip(bB, gainB, b_notes):
        ax1.text(b.get_x() + b.get_width()/2, g + 0.8, lbl,
                 ha="center", va="bottom", fontsize=6.3, fontweight="bold", color=EM_HI)

    ax1.annotate("50%-zero on Port B vs Port A:\n• BF16: +12.6% vs +6.9%\n• MXFP8: +16.6% vs +4.6% (3.6×!)\nZero cuBLAS · Zero HBM/L2",
                 xy=(1.16, 36.1), xytext=(1.88, 25.5),
                 fontsize=6.4, fontweight="bold", color="#FCD34D",
                 bbox=dict(boxstyle="round,pad=0.30", facecolor="#1F1707", edgecolor=AMBER, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.0, connectionstyle="arc3,rad=0.18"))

    ax1.set_xticks(x); ax1.set_xticklabels(fmts, fontsize=7.6, fontweight="bold", color=INK)
    ax1.set_ylim(0, 46.5)
    ax1.set_ylabel("Throughput Gain vs (Rand A, Rand B) at 1100 W (%)")
    ax1.set_title("A. Raw Symmetric M128×N128 tcgen05 Port Asymmetry", pad=36, fontsize=9.1)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.115), ncol=1, fontsize=6.5)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: BF16 8192^3 Bit-Transition Entropy Law (Swap / F.linear % Delta)
    cases = [
        "SwiGLU Pruned (~35%Z)",
        "W-ONLY BF12 (Dense X)",
        "Bernoulli 50%Z (rand)",
        "Real SwiGLU (silu·u)",
        "Real ReLU 50%Z (sgn=0)",
        "Dense Gauss (ctrl)",
        "ReLU² 75%Z (sgn=0)",
        "Positive |N| (0%Z, sgn=0)",
        "Struct Even-Odd 50%Z",
        "Struct 2:4 50%Z",
        "ReLU² 90%Z (sgn=0)",
    ]
    deltas = [4.71, 4.26, 4.24, 0.60, 0.30, -0.36, -3.80, -4.97, -5.39, -5.66, -10.18]
    y = np.arange(len(cases))
    cols = [AMBER if d > 1.5 else (EM_C if d < -1.5 else RC_C) for d in deltas]
    ax2.barh(y, deltas, height=0.66, color=cols, edgecolor=BG, lw=0.7)
    ax2.axvline(0.0, color=INK, lw=0.9)

    for yi, d in zip(y, deltas):
        if d >= 0:
            ax2.text(d + 0.25, yi, f"+{d:.2f}%", va="center", ha="left", fontsize=6.7,
                     fontweight="bold" if d > 1.5 else "normal", color="#FCD34D" if d > 1.5 else MUTED)
        else:
            ax2.text(d - 0.25, yi, f"{d:.2f}%", va="center", ha="right", fontsize=6.7,
                     fontweight="bold" if d < -1.5 else "normal", color=EM_HI if d < -1.5 else MUTED)

    ax2.text(9.3, 8.9, "← F.linear wins\n(X on Port B:\nstructured / high-Z\nor sign=0)",
             fontsize=6.2, color=EM_HI, ha="right",
             bbox=dict(boxstyle="round,pad=0.26", facecolor="#072219", edgecolor=EM_C, lw=0.8))
    ax2.text(9.3, 4.4, "Swap wins →\n(X on Port A:\nunstructured 0↔nz\nexp toggles!)",
             fontsize=6.2, color="#FCD34D", ha="right",
             bbox=dict(boxstyle="round,pad=0.26", facecolor="#1F1707", edgecolor=AMBER, lw=0.8))

    ax2.set_yticks(y); ax2.set_yticklabels(cases, fontsize=6.9, color=INK)
    ax2.invert_yaxis()
    ax2.set_xlim(-13.2, 9.7)
    ax2.set_xlabel("Swap(X, W) / F.linear(W, X) Delta on B300 1100 W BF16 8192³ (%)")
    ax2.set_title("B. BF16 Bit-Transition Entropy Law (0 Bit Diffs)", pad=26, fontsize=9.1)
    ax2.grid(axis="x", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_port_b_and_entropy.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig23_b300_acollector_and_governor():
    """Note #013 Figure 2: Verified A-Collector 1100W Gains + Live 2ms Power-Governor Oscilloscope."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: A-Collector Verified Gains (Raw M128xN256 + Real TMA GEMM 8kx12kx8k)
    labels = [
        "Real TMA BF16\n(8k×12k×8k, Dense)",
        "Real TMA BF16\n(+4w LDS Epil.)",
        "Real TMA MXFP8\n(8k×12k×8k, Dense)",
        "Real TMA MXFP8\n(+4w LDS Epil.)",
        "Raw M128×N256\nMXFP8 (1100 W)",
        "Raw M128×N256\nNVFP4 (1100 W)",
        "Real BF16 Stacked\n(+Port-B 75%Z)",
        "Real MXFP8 Stacked\n(+Port-B 75%Z)",
    ]
    gains = [7.66, 5.63, 1.48, 5.62, 8.29, 5.44, 29.09, 27.18]
    cols  = [S10_C, S10_C, S9_C, S9_C, INDIGO, INDIGO, EM_C, EM_C]
    y = np.arange(len(labels))
    ax1.barh(y, gains, height=0.66, color=cols, edgecolor=BG, lw=0.7)

    notes = [
        "+7.66% (990→1066 TF)",
        "+5.63% (901→952 TF)",
        "+1.48% (1848→1875 TF)",
        "+5.62% (1656→1749 TF)",
        "+8.29% (3.43→3.71 PF)",
        "+5.44% (8.62→9.09 PF)",
        "+29.09% (→1278 TF)",
        "+27.18% (→2350 TF)",
    ]
    for yi, g, nt in zip(y, gains, notes):
        ax1.text(g + 0.45, yi, nt, va="center", ha="left", fontsize=6.4,
                 fontweight="bold" if g > 6 else "normal",
                 color=EM_HI if g > 20 else ("#E2E8F0" if g > 5 else MUTED))

    ax1.text(29.0, 2.2, "Exact A-Collector HW Rules:\n• 1-slot untagged 128×32B\n• N_reuse=256 (elect.sync)\n• commit / .lastuse clears\n• Drains iff Δt > T_MMA\n  (32 / 64 / 128 cy)\n• +56% M128×N128 LDS.128",
             fontsize=6.2, color="#BAE6FD", ha="right", va="center",
             bbox=dict(boxstyle="round,pad=0.30", facecolor="#0B192C", edgecolor=S10_C, lw=0.8))

    ax1.set_yticks(y); ax1.set_yticklabels(labels, fontsize=6.6, color=INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 41.0)
    ax1.set_xlabel("Throughput Gain vs Baseline SS at B300 1100 W (%)")
    ax1.set_title("A. Hardware A-Collector (0 Bit Diffs, 0 Memcheck Err)", pad=22, fontsize=9.1)
    ax1.grid(axis="x", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: Live 2ms %clock64/%globaltimer Oscilloscope (parsed directly from logs!)
    def parse_osc(path, tag):
        ts, mhz = [], []
        if os.path.exists(path):
            for ln in open(path):
                if ln.strip().startswith(tag) and "t=" in ln and "MHz" in ln:
                    parts = ln.split("t=")[1].split("ms")
                    t = float(parts[0].strip())
                    f = float(parts[1].split(":")[1].replace("SM_clk =", "").replace("MHz", "").strip())
                    if t <= 260.0:
                        ts.append(t); mhz.append(f)
        return np.array(ts), np.array(mhz)

    t_bf, f_bf = parse_osc("/workspace/tmp/rd4_paper1_power_wall/logs/exp3_b300_osc_all.log", "BF16 ")
    t_fp, f_fp = parse_osc("/workspace/tmp/rd4_paper1_power_wall/logs/exp3_b300_osc_all.log", "MXFP8 ")
    t_nv, f_nv = parse_osc("/workspace/tmp/rd4_paper1_power_wall/logs/exp3_b300_osc_all.log", "NVFP4 ")
    # Parse SM120 cuBLAS 400W PID undershoot from sm120_wave1.log
    t_sm, f_sm = [], []
    w1_path = "/workspace/tmp/rd4_silicon_2026-12-08/logs/sm120_wave1.log"
    if os.path.exists(w1_path):
        in_osc = False
        for ln in open(w1_path):
            if "[PART 3A]" in ln: in_osc = True; continue
            if "[PART 3B]" in ln: break
            if in_osc and "t=" in ln and "SM_clk =" in ln:
                t = float(ln.split("t=")[1].split("ms")[0].strip())
                f = float(ln.split("SM_clk =")[1].split("MHz")[0].strip())
                if t <= 210.0:
                    t_sm.append(t); f_sm.append(f)
    t_sm, f_sm = np.array(t_sm), np.array(f_sm)

    ax2.plot(t_nv, f_nv, color=EM_C,  lw=1.7, label="B300 NVFP4 (60 ms turbo)")
    ax2.plot(t_bf, f_bf, color=S10_C, lw=1.7, label="B300 BF16 (50 ms turbo)")
    ax2.plot(t_fp, f_fp, color=INDIGO, lw=1.5, label="B300 MXFP8 (54 ms turbo)")
    ax2.plot(t_sm, f_sm, color=CORAL, lw=1.8, linestyle="-", label="SM120 400W cuBLAS (60 ms → 1,168 MHz PID!)")

    ax2.axvspan(0, 50, color=EM_C, alpha=0.07)
    ax2.axvline(50, color=AMBER, linestyle="--", lw=1.0)
    ax2.text(53, 2110, "50 ms B300\nturbo cliff", fontsize=6.4, fontweight="bold", color="#FCD34D", va="top")

    ax2.annotate("SM120 −51% PID undershoot\n(1,168 MHz @ 102–132 ms)\nInvisible to 100 ms NVML!",
                 xy=(112, 1168), xytext=(126, 1290),
                 fontsize=6.3, fontweight="bold", color="#FCA5A5",
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#220A0A", edgecolor=CORAL, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0, connectionstyle="arc3,rad=0.15"))

    ax2.set_xlim(0, 220)
    ax2.set_ylim(1050, 2550)
    ax2.set_xlabel("Time from Cold-Idle Kernel Launch (ms, 2 ms %clock64 bins)")
    ax2.set_ylabel("Instantaneous SM Clock (MHz)")
    ax2.set_title("B. Sub-ms Power Governor Oscilloscope (B300 vs SM120)", pad=22, fontsize=9.1)
    ax2.grid(True, linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper right", fontsize=6.2)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_acollector_and_governor.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig24_gb202_vs_gb300_l2_and_zp():
    """Note #014 Figure 1: GB202 2.5x Compressed L2 vs GB300 Comptag + Real dflash BF16 GEMV."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: COMP_GENERIC=1 Working-Set Sweep (GB202 vs GB300)
    sz_sm = [64, 128, 160, 192, 224, 256, 320, 384, 512, 4096, 8192]
    sm_raw = [8.78, 8.69, 6.19, 3.08, 1.98, 1.95, 1.95, 1.96, 1.95, 1.95, 1.95]
    sm_t1  = [9.98, 9.99, 10.14, 10.06, 9.99, 10.13, 9.28, 7.35, 7.35, 7.35, 7.35]
    sm_t2  = [10.05, 9.89, 9.96, 10.09, 9.96, 9.96, 8.06, 3.85, 3.87, 3.87, 3.87]
    sm_t0  = [10.05, 9.87, 10.05, 10.07, 10.19, 10.21, 10.14, 10.17, 10.22, 10.49, 10.53]

    sz_b3 = [64, 128, 160, 256, 320, 512, 4096]
    b3_t1  = [18.11, 9.50, 9.53, 9.61, 9.33, 9.51, 9.51]
    b3_t0  = [18.10, 17.55, 17.76, 15.94, 14.50, 14.68, 15.35]

    ax1.plot(sz_b3, b3_t0, "o-", color=EM_HI,  lw=1.9, ms=4.5, label="B300 Tier-0 Comptag (15.35 TB/s @ 4 GiB)")
    ax1.plot(sz_b3, b3_t1, "s--", color=AMBER, lw=1.6, ms=4.0, label="B300 Tier-1 4:1 (decompressed L2 → 1×)")
    ax1.plot(sz_sm, sm_t0, "^-", color=S10_C,  lw=1.7, ms=4.2, label="SM120 Tier-0 Comptag (10.53 TB/s @ 8 GiB)")
    ax1.plot(sz_sm, sm_t2, "D-", color=INDIGO, lw=1.7, ms=4.0, label="SM120 Tier-2 2:1 (compressed L2 → 2.5×!)")
    ax1.plot(sz_sm, sm_raw, "x:", color=CORAL, lw=1.5, ms=4.5, label="SM120 RAW (uncompressed 128 MiB L2)")

    ax1.axvline(128, color=MUTED, linestyle=":", lw=1.0)
    ax1.text(134, 19.3, "128 MiB\nphys L2", fontsize=6.3, color=MUTED, va="top")
    ax1.annotate("GB202 stores 2:1/4:1\ncompressed in L2 SRAM!\n9.96 TB/s @ 256 MiB (5.1×)",
                 xy=(256, 9.96), xytext=(480, 12.2),
                 fontsize=6.2, fontweight="bold", color="#C7D2FE",
                 bbox=dict(boxstyle="round,pad=0.26", facecolor="#14142E", edgecolor=INDIGO, lw=0.8),
                 arrowprops=dict(arrowstyle="->", color=INDIGO, lw=0.9))

    ax1.set_xscale("log", base=2)
    ax1.set_xticks([64, 128, 256, 512, 1024, 4096, 8192])
    ax1.set_xticklabels(["64M", "128M", "256M", "512M", "1G", "4G", "8G"], fontsize=7.2)
    ax1.set_ylim(0, 20.5)
    ax1.set_xlabel("Working Set Size (MiB / GiB)")
    ax1.set_ylabel("Effective Read Bandwidth (TB/s)")
    ax1.set_title("A. GB202 (2.5× L2 SRAM) vs GB300 (1× L2 + Comptag)", pad=22, fontsize=9.1)
    ax1.grid(True, linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="lower left", fontsize=6.0)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: Real dflash_qwen3_8b_block7 BF16 GEMV (B=1) across SM120 128 MiB L2 Boundary
    wsz = ["96M", "128M", "144M", "160M", "160M\nfc.wt", "176M", "192M", "256M"]
    raw_bw = [5.567, 6.457, 2.082, 1.923, 1.870, 1.919, 1.922, 1.936]
    noc_bw = [6.025, 4.108, 1.914, 1.916, 0.000, 1.922, 1.868, 1.935]
    zp_bw  = [6.191, 5.878, 4.243, 2.993, 2.964, 2.346, 2.275, 2.364]
    x = np.arange(len(wsz)); w = 0.28

    ax2.bar(x - w, raw_bw, w, color=RC_C,  edgecolor=BG, lw=0.7, label="RAW BF16")
    # Plot ZP-NOCMP except standalone fc.wt where not measured
    nx = [i for i, v in enumerate(noc_bw) if v > 0]
    nv = [v for v in noc_bw if v > 0]
    ax2.bar(np.array(nx), nv, w, color=S9_C, edgecolor=BG, lw=0.7, label="ZP-NOCMP (layout ctrl)")
    b3 = ax2.bar(x + w, zp_bw, w, color=EM_C, edgecolor=BG, lw=0.7, label="ZP-COMP (COMP_GENERIC=1)")

    ax2.axvspan(1.5, 4.5, color=EM_C, alpha=0.08)
    for i in [1, 2, 3, 4, 7]:
        ratio = zp_bw[i] / raw_bw[i]
        col = EM_HI if ratio > 1.4 else (CORAL if ratio < 1.0 else "#BAE6FD")
        ax2.text(x[i] + w, zp_bw[i] + 0.14, f"{ratio:.2f}×", ha="center", va="bottom",
                 fontsize=6.6, fontweight="bold", color=col)

    ax2.annotate("Sweet spot: 128–160 MiB\n(lo+mid ≤ 120 MiB fits L2!)\n• 144M: 4.24 TB/s (2.04×)\n• TMA S2G KV: 1.99×\n• Fix: ca.L2::256B (no LDG.E.EF)",
                 xy=(2 + w, 4.45), xytext=(3.15, 5.15),
                 fontsize=6.1, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#072219", edgecolor=EM_C, lw=0.85),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=0.95, connectionstyle="arc3,rad=0.15"))

    ax2.set_xticks(x); ax2.set_xticklabels(wsz, fontsize=7.0, fontweight="bold", color=INK)
    ax2.set_ylim(0, 7.6)
    ax2.set_ylabel("Effective BF16 Weight Bandwidth (TB/s, B=1)")
    ax2.set_title("B. Real dflash BF16 GEMV Across SM120 L2 Cliff (0 Diffs)", pad=22, fontsize=9.1)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper right", fontsize=6.1)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_gb202_vs_gb300_l2_and_zp.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig25_b300_ts_ldl_and_tma_p2p():
    """Note #014 Figure 2: Exact LDL/STL L1 Spill Cliff + Alias-Free Stride Camping & TMA P2P."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: LDL/STL Local-Memory Spill Latency Cliff (128 thr/SM)
    spills = [32, 64, 128, 256, 512, 1024, 2048]
    b3_0k   = [114.8, 78.2, 56.8, 47.0, 45.0, 42.3, 42.4]
    b3_228k = [113.4, 78.2, 56.8, 47.4, 49.4, 47.8, 241.1]
    sm_0k   = [124.8, 86.2, 61.5, 54.9, 52.8, 55.7, 51.7]
    sm_64k  = [119.4, 84.3, 61.5, 54.6, 56.4, 58.2, 189.3]

    ax1.plot(spills, b3_228k, "o-", color=CORAL, lw=2.0, ms=5.0, label="B300 SMEM=228 KB (28 KB L1 left → 5.04× cliff!)")
    ax1.plot(spills, sm_64k,  "s-", color=AMBER, lw=1.9, ms=4.8, label="SM120 SMEM=64 KB (64 KB L1 left → 3.25× cliff!)")
    ax1.plot(spills, b3_0k,   "^--", color=EM_C, lw=1.4, ms=4.0, label="B300 SMEM=0 KB (256 KB L1: flat 42 cy)")
    ax1.plot(spills, sm_0k,   "d:", color=S10_C, lw=1.4, ms=4.0, label="SM120 SMEM=0 KB (128 KB L1: flat 52 cy)")

    ax1.annotate("B300: 47.8 → 241.1 cy (5.04×!)\nSafety cap: ≤ 56 spill regs/thr\nUSETMAXREG swap: 122 cy (~60 ns)",
                 xy=(2048, 241.1), xytext=(120, 210),
                 fontsize=6.1, fontweight="bold", color="#FCA5A5",
                 bbox=dict(boxstyle="round,pad=0.28", facecolor="#220A0A", edgecolor=CORAL, lw=0.9),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.0, connectionstyle="arc3,rad=-0.10"))

    ax1.annotate("ptxas 13.3 trap:\n__syncthreads() join takes\nmin(208,40)=40 → 1,774 spills!\nFix: disjoint CFG + bar.sync → 0",
                 xy=(2048, 189.3), xytext=(110, 128),
                 fontsize=6.0, fontweight="bold", color="#FCD34D",
                 bbox=dict(boxstyle="round,pad=0.26", facecolor="#1F1707", edgecolor=AMBER, lw=0.85),
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=0.95, connectionstyle="arc3,rad=0.10"))

    ax1.set_xscale("log", base=2)
    ax1.set_xticks(spills)
    ax1.set_xticklabels(["32B", "64B", "128B", "256B", "512B", "1KB", "2KB"], fontsize=7.2)
    ax1.set_ylim(20, 285)
    ax1.set_xlabel("Spill Allocation per Thread (128 threads/SM, 4B warp-interleaved)")
    ax1.set_ylabel("LDL/STL Latency per 32 B Sector (cycles)")
    ax1.set_title("A. Unified L1/SMEM Register-Spill Cliff (B300 & SM120)", pad=52, fontsize=9.1)
    ax1.grid(True, linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.19), ncol=1, fontsize=5.9)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: Alias-Free SM120 GDDR7 Stride Camping (Mode B, 512 MiB unique cold-L2) + Inset P2P bars
    strides = ["4K", "8K", "16K", "32K", "64K", "128K", "256K", "512K"]
    unpad = [1910.2, 1910.2, 1916.2, 1902.0, 1879.8, 1840.1, 1625.4, 1408.9]
    pad128 = [1882.8, 1880.0, 1874.6, 1888.0, 1852.9, 1696.7, 1710.3, 1747.0]
    x = np.arange(len(strides)); w = 0.34
    ax2.bar(x - w/2, unpad,  w, color=S9_C, edgecolor=BG, lw=0.7, label="Unpadded (+0 B, 512 MiB cold-L2)")
    ax2.bar(x + w/2, pad128, w, color=EM_C, edgecolor=BG, lw=0.7, label="+128 B Row Pad (+24.0% @ 512 KB!)")

    ax2.text(2.0, 1965, "4–64 KB FLAT (1.88–1.92 TB/s)\nPagedAttn KV blocks SAFE!",
             ha="center", va="bottom", fontsize=6.3, fontweight="bold", color="#BAE6FD")
    ax2.annotate("−26.5% camp\n+128 B pad →\n+24.0% cure!",
                 xy=(7 - w/2, 1408.9), xytext=(4.85, 1140),
                 fontsize=6.2, fontweight="bold", color=EM_HI,
                 bbox=dict(boxstyle="round,pad=0.26", facecolor="#072219", edgecolor=EM_C, lw=0.85),
                 arrowprops=dict(arrowstyle="->", color=EM_HI, lw=0.95))

    ax2.text(0.03, 0.06,
             "SM120 PCIe Gen5 NODE Two-Shot BF16 AllReduce (64 MiB, 0 diffs):\n"
             "• TMA Store Push (1 thr/CTA): 100.6 GB/s (+18.4% vs Pull)\n"
             "• STG.128 Push (256 thr):      100.6 GB/s (exact wire parity)\n"
             "• TMA Load Pull (double-buf):   85.0 GB/s (non-posted MRd)\n"
             "• 3-GPU 6-way Root-Complex Ring: 60.0 GB/s (−40% collapse!)",
             transform=ax2.transAxes, fontsize=6.0, family="monospace", color="#E2E8F0",
             bbox=dict(boxstyle="round,pad=0.30", facecolor=PANEL, edgecolor=EDGE, lw=0.9))

    ax2.set_xticks(x); ax2.set_xticklabels(strides, fontsize=7.2, fontweight="bold", color=INK)
    ax2.set_ylim(0, 2240)
    ax2.set_xlabel("Row Stride (Alias-Free 4 GiB Pool; 4 MB TLB cliff → 601 GB/s)")
    ax2.set_ylabel("Cold-L2 GDDR7 Bandwidth (GB/s)")
    ax2.set_title("B. Alias-Free SM120 Stride Camping & TMA P2P Push", pad=36, fontsize=9.1)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.13), ncol=1, fontsize=6.1)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_ts_ldl_and_tma_p2p.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig26_b300_sm120_determinism_k96():
    """Note #015 Figure 1: Cross-Arch Bit-Identity Matrix (B300 x SM120 + K=96 Trap) & cuBLASLt Split-K Sweep."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: Heatmap of B300 vs SM120 Equivalence Matrix (0=exact, 1=diverge, -1=N/A)
    rows = ["BF16 (K16)", "MXFP8 (b32)", "MX-E3M4 (b32)", "W4A8 (b32)", "NVFP4 (b16)", "MXFP4 UNIF", "MXFP4 VARY", "SFU (ex2/rsq)"]
    cols = ["B300\n1-CTA TS", "B300\n2-CTA SS", "B300\n.WS", "B300\nA_COLL", "SM120\nMMA", "B300\nK=96"]
    mat = np.array([
        [ 0,  0,  0,  0,  0, -1],
        [ 0,  0,  0,  0,  0, -1],
        [ 0,  0, -1,  0,  0, -1],
        [ 0,  0, -1,  0,  0, -1],
        [ 0,  0, -1,  0,  0, -1],
        [ 0,  0, -1,  0,  0,  0],
        [ 0,  0, -1,  0,  0,  1],  # 204/1024 DIVERGE!
        [-1, -1, -1, -1,  0, -1],
    ])
    cmap_vals = {0: "#064E3B", 1: "#7F1D1D", -1: "#1A1A22"}
    for r in range(len(rows)):
        for c in range(len(cols)):
            v = mat[r, c]
            rect = plt.Rectangle((c - 0.46, r - 0.43), 0.92, 0.86, facecolor=cmap_vals[v],
                                 edgecolor=EM_C if v == 0 else (CORAL if v == 1 else GRID), lw=1.0)
            ax1.add_patch(rect)
            if v == 0:
                txt = "0/768" if r == 7 else "0/1024"
                ax1.text(c, r, f"{txt}\n0 ULP", ha="center", va="center", fontsize=6.0, fontweight="bold", color=EM_HI)
            elif v == 1:
                ax1.text(c, r, "204/1024\nULP=16!", ha="center", va="center", fontsize=6.0, fontweight="bold", color="#FCA5A5")
            else:
                ax1.text(c, r, "—", ha="center", va="center", fontsize=7.0, color=DIM)

    ax1.set_xlim(-0.55, len(cols) - 0.45)
    ax1.set_ylim(len(rows) - 0.45, -0.55)
    ax1.set_xticks(range(len(cols))); ax1.set_xticklabels(cols, fontsize=6.8, fontweight="bold", color=INK)
    ax1.set_yticks(range(len(rows))); ax1.set_yticklabels(rows, fontsize=6.8, fontweight="bold", color=INK)
    ax1.set_title("A. B300 × SM120 Adversarial K=192 Bit-Identity Matrix", pad=16, fontsize=9.1)
    for sp in ax1.spines.values(): sp.set_visible(False)
    ax1.tick_params(length=0)

    # Panel B: REAL Pretrained 5L Qwen3-8B 64-Step Autoregressive Rollout GRPO IS-Ratio Trajectory!
    D_p1 = "/workspace/tmp/arxiv_2026_blackwell/paper1_determinism/logs"
    V = 32768
    def lsm(a):
        m = a.max(axis=-1, keepdims=True)
        e = np.exp(a - m)
        return (a - m) - np.log(e.sum(axis=-1, keepdims=True))
    m1_sm = np.fromfile(f"{D_p1}/rollout_sm120_stock_BF16_m1.bin", dtype=np.float32).reshape(64, V)
    tr_b3 = np.fromfile(f"{D_p1}/rollout_sm120_stock_BF16_tr2048.bin", dtype=np.float32).reshape(64, V)
    lp_r = lsm(m1_sm.astype(np.float64))
    lp_t = lsm(tr_b3.astype(np.float64))
    yt = m1_sm.argmax(axis=-1)
    d_lp = np.array([lp_t[t, yt[t]] - lp_r[t, yt[t]] for t in range(64)])
    r_step = np.exp(d_lp)
    cum_r = np.exp(np.cumsum(d_lp))
    steps = np.arange(1, 65)

    ax2.plot(steps, cum_r, color=CORAL, lw=2.0, label="Stock cuBLASLt BF16: Π r_t (→ 0.8940, −10.60%!)")
    ax2.plot(steps, r_step, color=AMBER, lw=1.0, alpha=0.85, linestyle=":", label="Stock cuBLASLt BF16: per-token r_t (max ±2.47%)")
    ax2.axhline(1.0, color=EM_C, lw=1.9, linestyle="--", label="Fixed-K DET (BF16/MXFP8/NVFP4): exact 1.000000")
    ax2.axvline(10, color=S10_C, linestyle="-.", lw=1.1)
    ax2.text(11.8, 1.015,
             "Step 9: Greedy fork vs.\ncanonical BF16 (52/64 tok!)\n• M≤512 KL: 4.5–7.7e-5\n• M=2048: 0/32,768 exact!",
             fontsize=6.0, fontweight="bold", color="#BAE6FD",
             bbox=dict(boxstyle="round,pad=0.26", facecolor="#0B192C", edgecolor=S10_C, lw=0.85))

    ax2.set_xlim(1, 64)
    ax2.set_ylim(0.875, 1.078)
    ax2.set_xlabel("Autoregressive Step t (Real 5L Qwen3-8B, V=32,768, WikiText)")
    ax2.set_ylabel("GRPO Importance-Sampling Ratio r_t & Π r_k")
    ax2.set_title("B. Real Qwen3-8B 64-Step Rollout vs. B300 M=2048 Trainer", pad=16, fontsize=9.1)
    ax2.grid(True, linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="lower left", fontsize=6.0)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_sm120_determinism_k96.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig27_w4a8_tma16u4_and_clean_pareto():
    """Note #015 Figure 2: Zero-ALU TMA 16U4 + W4A8 Silicon Throughput & Clean 16,352-Token Pareto."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), dpi=300)
    fig.patch.set_facecolor(BG)

    # Panel A: TMA 16U4_ALIGN16B Hardware Unpack & B300 1100W W4A8 Raw Ceiling
    cats = ["SM120 TMA\nUINT8 vs 16U4", "B300 TMA\nUINT8 vs 16U4", "B300 Decode\n512M B=32", "B300 1100W\nRaw M128×N256"]
    base_norm = [1.0, 1.0, 1.0, 1.0]
    w6_norm   = [2228.0/1954.1, 6441.9/6700.2, 4946/4369, 3.500/3.425]
    w4_norm   = [3632.4/1954.1, 9560.3/6700.2, 5699/4369, 3.763/3.425]  # raw W4A8+A_COLL

    x = np.arange(len(cats)); w = 0.25
    ax1.bar(x - w, base_norm, w, color=RC_C,  edgecolor=BG, lw=0.7, label="8-bit MXFP8 / UINT8 (1.00×)")
    b6 = ax1.bar(x,     w6_norm,   w, color=S10_C, edgecolor=BG, lw=0.7, label="6-bit W6A8 / 16U6 (−25% VRAM)")
    b4 = ax1.bar(x + w, w4_norm,   w, color=EM_C,  edgecolor=BG, lw=0.7, label="4-bit W4A8 / 16U4 (−50% VRAM, 0 ALU)")

    w4_lbls = ["1.86×\n3.63 Te/s", "1.43×\n9.56 Te/s", "1.30×\n5.70 TB/s*", "1.10×\n3.76 PF"]
    for bar, v, lb in zip(b4, w4_norm, w4_lbls):
        ax1.text(bar.get_x() + bar.get_width()/2, v + 0.03, lb, ha="center", va="bottom",
                 fontsize=6.3, fontweight="bold", color=EM_HI)
    for bar, v in zip(b6, w6_norm):
        ax1.text(bar.get_x() + bar.get_width()/2, v + 0.03, f"{v:.2f}×", ha="center", va="bottom",
                 fontsize=6.1, color="#BAE6FD")

    ax1.text(0.98, 0.96,
             "*Honest occupancy note:\n"
             "Small non-Split-K shapes (4k×4k,\n"
             "12k×4k) under-fill 148 SMs →\n"
             "1.00–1.09× decode; saturating\n"
             "≥256 MiB unlocks 1.30–1.34×.\n"
             "E2E prefill: 2.46 PF (+13.4%\n"
             "vs our MXFP8; < cuBLASLt FP8).",
             transform=ax1.transAxes, ha="right", va="top", fontsize=5.9, color="#FCD34D",
             bbox=dict(boxstyle="round,pad=0.28", facecolor="#1F1707", edgecolor=AMBER, lw=0.8))

    ax1.set_xticks(x); ax1.set_xticklabels(cats, fontsize=6.9, fontweight="bold", color=INK)
    ax1.set_ylim(0, 2.28)
    ax1.set_ylabel("Relative Speedup vs 8-bit Baseline (×)")
    ax1.set_title("A. Zero-ALU W4A8 Hardware Plumbing (B300 & SM120)", pad=38, fontsize=9.1)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.135), ncol=2, fontsize=5.9)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: CLEAN 16,352-Token (Wiki+C4+Code+Tech, ZERO Repetition!) Qwen3.5-0.8B 186L Pareto
    pts = [
        ("MX-E3M4",   8.25, 0.004708, EM_HI,  (-1.35, -0.003), "o"),
        ("MXFP8",     8.25, 0.016244, RC_C,   (-1.22,  0.014), "s"),
        ("W6A8",      6.25, 0.012893, S10_C,  ( 0.08,  0.014), "*"),
        ("Hyb 5.54b", 5.54, 0.054454, EM_C,   ( 0.10,  0.005), "o"),
        ("Hyb 5.15b", 5.15, 0.074031, EM_C,   ( 0.10,  0.005), "o"),
        ("Hyb 4.81b", 4.81, 0.092747, EM_C,   ( 0.10,  0.005), "o"),
        ("W4A8-MSE",  4.25, 0.177029, EM_HI,  ( 0.11, -0.019), "*"),
        ("W4A8 RTN",  4.25, 0.204979, INDIGO, ( 0.11, -0.004), "o"),
        ("NVINT4+H16",4.50, 0.180965, AMBER,  ( 0.10,  0.001), "^"),
        ("NVFP4",     4.50, 0.218068, CORAL,  ( 0.10,  0.003), "D"),
        ("NVFP4+H16", 4.50, 0.266886, CORAL,  ( 0.10, -0.009), "x"),
        ("NVINT4",    4.50, 0.272745, MUTED,  ( 0.10,  0.007), "v"),
    ]
    # Native W4A8-MSE -> Hybrids -> W6A8 -> MX-E3M4 Pareto curve
    px = [4.25, 4.81, 5.15, 5.54, 6.25, 8.25]
    py = [0.177029, 0.092747, 0.074031, 0.054454, 0.012559, 0.004708]
    ax2.plot(px, py, "--", color=EM_C, lw=1.4, alpha=0.8, label="Zero-ALU E3M4-act Pareto (W4A8↔W6A8)")

    for name, bpw, kl, col, (dx, dy), mk in pts:
        sz = 105 if mk == "*" else 56
        ax2.scatter([bpw], [kl], s=sz, marker=mk, color=col,
                    edgecolor="#FFFFFF" if mk != "x" else None, linewidth=0.7, zorder=5)
        ax2.text(bpw + dx, kl + dy, f"{name} ({kl:.3f})", fontsize=5.9,
                 fontweight="bold" if mk == "*" else "normal",
                 color=col if col != RC_C else MUTED)

    ax2.text(0.98, 0.96,
             "Clean 16,352-tok (Wiki+C4+Code+Tech)\n"
             "Qwen3.5-0.8B (186L, BF16 PPL=11.45):\n"
             "• W4A8-MSE (4.25b) beats NVFP4 & NVINT4+H16\n"
             "  on KL/Top-1 (NVINT4+H16 edges PPL 13.6 vs 13.9)\n"
             "• RHT hurts log-grid E2M1, helps uniform E0M3\n"
             "• Pure 4b PTQ on 0.8B still +21% ΔPPL → use Hybrid!",
             transform=ax2.transAxes, ha="right", va="top", fontsize=5.7, color="#D4D4DC",
             bbox=dict(boxstyle="round,pad=0.28", facecolor=PANEL, edgecolor=EDGE, lw=0.85))

    ax2.set_xlim(3.95, 8.65)
    ax2.set_ylim(-0.015, 0.305)
    ax2.set_xlabel("Effective Weight Bits per Parameter (bpw, incl. block scales)")
    ax2.set_ylabel("KL Divergence vs BF16 (16,352 tokens · lower = better)")
    ax2.set_title("B. Clean 16k-Token 186L Qwen3.5-0.8B Pareto Frontier", pad=38, fontsize=9.1)
    ax2.grid(True, linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.115), ncol=1, fontsize=6.0)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_w4a8_tma16u4_and_clean_pareto.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


def fig28_b300_greenctx_and_ws_morph():
    """Companion Figure for Notes #013 (6s Steady-State & GreenCtx) & #014 (Concurrent WS setmaxnreg)."""
    # 1) Note #013 Figure 3: Clean 6-19s Steady-State Energy & cuGreenCtxCreate SM-Partitioned 2-Stream
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4), dpi=300)
    fig.patch.set_facecolor(BG)

    arms = ["Contig\n(218 ms)", "Interlv\n(27 ms)", "Interlv\n(4.5 ms)", "Unpart\n2-Strm", "GreenCtx\n112||36", "GreenCtx\n128||20"]
    wall = [573.23, 546.87, 535.91, 715.47, 1118.71, 1892.26]
    mj   = [127.94, 128.07, 135.26, 150.01, 174.61, 225.26]
    cols = [RC_C, EM_C, S10_C, AMBER, CORAL, "#991B1B"]
    x = np.arange(len(arms))
    bars = ax1.bar(x, wall, width=0.58, color=cols, edgecolor=BG, lw=0.8)
    for b, wv, e in zip(bars, wall, mj):
        ax1.text(b.get_x() + b.get_width()/2, wv + 30, f"{wv:.0f} ms\n({e:.1f} mJ)",
                 ha="center", va="bottom", fontsize=6.4, fontweight="bold",
                 color=EM_HI if wv < 550 else ("#FCA5A5" if wv > 900 else "#E2E8F0"))

    ax1.text(0.03, 0.96,
             "Clean 10-round steady-state (5.4–18.9 s, ≥54 NVML ticks):\n"
             "• PollW ≈ EngW within ±1.5% (eliminates 500 ms aliasing!)\n"
             "• 27 ms burst: −4.6% wall at EXACT ISO-ENERGY (128.1 mJ/tok)\n"
             "• 4.5 ms burst: −6.5% wall (+5.7% J, convex V²f curve)\n"
             "• GreenCtx starves 7.3 TB/s HBM3e (>100 SMs needed) → 2.1–3.5× slower!",
             transform=ax1.transAxes, va="top", fontsize=6.0, color="#D4D4DC",
             bbox=dict(boxstyle="round,pad=0.28", facecolor=PANEL, edgecolor=EDGE, lw=0.9))

    ax1.set_xticks(x); ax1.set_xticklabels(arms, fontsize=7.0, fontweight="bold", color=INK)
    ax1.set_ylim(0, 2280)
    ax1.set_ylabel("Wall Time per Round (ms, 384 GEMMs + 2.3 TB HBM)")
    ax1.set_title("A. B300 6 s Steady-State Energy & cuGreenCtxCreate Audit", pad=16, fontsize=9.1)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    # Panel B: Real Pretrained Qwen3-8B layers.0..3 Port-B Orientation (BF16 Full / SwiGLU / RealW BF12 / ReLU^2)
    cats = ["Up: Dense\nRealW BF16", "Up: SwiGLU\nRealW BF16", "Up: Dense\nRealW BF12", "Up: ReLU²\n90%Z", "Dn: Dense\nRealW BF12", "Dn: ReLU²\n90%Z"]
    flin = [1390.4, 1375.8, 1474.1, 1748.3, 1433.0, 1727.2]
    swap = [1403.8, 1392.8, 1523.1, 1585.4, 1464.4, 1543.3]
    x2 = np.arange(len(cats)); w2 = 0.34
    ax2.bar(x2 - w2/2, flin, w2, color=S9_C, edgecolor=BG, lw=0.7, label="F.linear(W, X) — X on Port B")
    ax2.bar(x2 + w2/2, swap, w2, color=EM_C, edgecolor=BG, lw=0.7, label="Swap(X, W) — W on Port B (0 diffs)")
    for i, (f, s) in enumerate(zip(flin, swap)):
        d = (s / f - 1.0) * 100.0
        top = max(f, s)
        col = EM_HI if d > 1.8 else ("#93C5FD" if d < -5 else MUTED)
        ax2.text(x2[i], top + 28, f"{d:+.1f}%", ha="center", va="bottom", fontsize=6.6, fontweight="bold", color=col)

    ax2.set_xticks(x2); ax2.set_xticklabels(cats, fontsize=6.6, fontweight="bold", color=INK)
    ax2.set_ylim(1000, 1960)
    ax2.set_ylabel("B300 1100 W Median Throughput (TFLOPS, 3-rd ABBA)")
    ax2.set_title("B. Real Pretrained Qwen3-8B Checkpoint Weights (layers.0..3)", pad=28, fontsize=9.1)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=2, fontsize=6.0)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_b300_greenctx_6s_and_qwen3w.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)

    # 2) Note #014 Figure 3: Non-Strawman 3-Arm Concurrent Warp-Specialized setmaxnreg (B300 & SM120!)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.3), dpi=300)
    fig.patch.set_facecolor(BG)

    cats = ["SM120\n24 KB", "SM120\n64 KB", "SM120\n96 KB", "B300\n24 KB", "B300\n192 KB", "B300\n224 KB"]
    s384 = [0.795, 0.922, 0.958, 0.471, 0.680, 0.752]
    s256 = [0.414, 0.420, 0.428, 0.436, 0.436, 0.436]
    ws384 = [0.328, 0.334, 0.354, 0.395, 0.397, 0.395]
    x = np.arange(len(cats)); w = 0.26
    ax1.bar(x - w, s384,  w, color=CORAL, edgecolor=BG, lw=0.7, label="Static 384 (168r, spills 400–432B stack!)")
    ax1.bar(x,     s256,  w, color=AMBER, edgecolor=BG, lw=0.7, label="Static 256 (255r, 0 spills, NO Producer WG)")
    ax1.bar(x + w, ws384, w, color=EM_C,  edgecolor=BG, lw=0.7, label="WS-Morph 384 (WG0=40, WG1..2=232, 0 spills)")
    for i in [1, 2, 4, 5]:
        ax1.text(x[i] + w + 0.03, max(ws384[i], s256[i]) + 0.025,
                 f"{s384[i]/ws384[i]:.2f}×\n({s256[i]/ws384[i]:.2f}×)",
                 ha="center", va="bottom", fontsize=6.1, fontweight="bold", color=EM_HI)
    ax1.set_xticks(x); ax1.set_xticklabels(cats, fontsize=7.0, fontweight="bold", color=INK)
    ax1.set_ylim(0, 1.18)
    ax1.set_ylabel("Wall Time (ms, passes=3, 512 MiB Cold DRAM)")
    ax1.set_title("A. Concurrent Producer||Consumer setmaxnreg (Beats Both!)", pad=38, fontsize=9.1)
    ax1.grid(axis="y", linestyle="--", color=GRID); ax1.set_axisbelow(True)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)
    leg1 = ax1.legend(loc="upper center", bbox_to_anchor=(0.5, 1.16), ncol=1, fontsize=5.9)
    for t in leg1.get_texts(): t.set_color("#D4D4DC")

    # Panel B: Honest Roofline Crossover Across passes = {1, 2, 3} (B300 224KB & SM120 96KB)
    ps = ["passes=1\n(DRAM-bound)", "passes=2\n(Transition)", "passes=3\n(Balanced WS)"]
    b3_vs256 = [0.827, 0.978, 1.104]
    b3_vs384 = [1.161, 1.528, 1.901]
    sm_vs256 = [1.020, 1.126, 1.208]
    sm_vs384 = [1.349, 2.106, 2.705]
    xp = np.arange(len(ps)); wp = 0.20
    ax2.bar(xp - 1.5*wp, b3_vs384, wp, color=S10_C, edgecolor=BG, lw=0.7, label="B300 (224K) vs Static384")
    ax2.bar(xp - 0.5*wp, b3_vs256, wp, color=S9_C,  edgecolor=BG, lw=0.7, label="B300 (224K) vs Static256")
    ax2.bar(xp + 0.5*wp, sm_vs384, wp, color=EM_C,  edgecolor=BG, lw=0.7, label="SM120 (96K) vs Static384")
    ax2.bar(xp + 1.5*wp, sm_vs256, wp, color=EM_HI, edgecolor=BG, lw=0.7, label="SM120 (96K) vs Static256")
    ax2.axhline(1.0, color=INK, linestyle="--", lw=0.9)
    for xi, (v1, v2, v3, v4) in enumerate(zip(b3_vs384, b3_vs256, sm_vs384, sm_vs256)):
        ax2.text(xi - 1.5*wp, v1 + 0.05, f"{v1:.2f}×", ha="center", va="bottom", fontsize=5.8, color="#BAE6FD")
        ax2.text(xi - 0.5*wp, v2 + 0.05, f"{v2:.2f}×", ha="center", va="bottom", fontsize=5.8, fontweight="bold", color=CORAL if v2 < 1 else "#93C5FD")
        ax2.text(xi + 0.5*wp, v3 + 0.05, f"{v3:.2f}×", ha="center", va="bottom", fontsize=5.8, fontweight="bold", color=EM_HI)
        ax2.text(xi + 1.5*wp, v4 + 0.05, f"{v4:.2f}×", ha="center", va="bottom", fontsize=5.8, color=EM_HI)
    ax2.set_xticks(xp); ax2.set_xticklabels(ps, fontsize=7.0, fontweight="bold", color=INK)
    ax2.set_ylim(0, 3.15)
    ax2.set_ylabel("Speedup of WS-Morph 384 (×, 0 Bit Diffs, 0 Memcheck Err)")
    ax2.set_title("B. Honest DRAM-vs-Compute Overlap Crossover", pad=38, fontsize=9.1)
    ax2.grid(axis="y", linestyle="--", color=GRID); ax2.set_axisbelow(True)
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)
    leg2 = ax2.legend(loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=2, fontsize=5.9)
    for t in leg2.get_texts(): t.set_color("#D4D4DC")

    fig.tight_layout(w_pad=1.6)
    fig.savefig(f"{OUT}/fig_concurrent_ws_setmaxnreg.png", dpi=300, bbox_inches="tight", facecolor=BG)
    plt.close(fig)


if __name__ == "__main__":
    art = make_dot_matrix_art()
    print("=== HERO DOT-MATRIX ART PREVIEW ===")
    print(art)
    fig1_dark(); fig2_dark(); fig3_dark(); fig4_dark(); fig5_dark(); fig6_dark()
    fig7_sm120_alu_subunits(); fig8_glm53_exl3_sass()
    fig9_zplane_dcc_tiers(); fig10_zplane_28wins()
    fig11_b300_fa4_causal(); fig12_b300_sass_audit()
    fig13_mxe3m4_e0m3_qwen35()
    fig14_b300_qfma4_w6a8(); fig15_b300_cluster_gather4()
    fig16_sm120_mxint8_qwen(); fig17_sm120_e5m2_dcc_p2p()
    fig18_b300_rf_tmem_smem(); fig19_b300_dualdie_host_tma()
    fig20_b300_power_wall_formats(); fig21_bf13_bf12_e2e()
    fig22_b300_port_b_and_entropy(); fig23_b300_acollector_and_governor()
    fig24_gb202_vs_gb300_l2_and_zp(); fig25_b300_ts_ldl_and_tma_p2p()
    fig26_b300_sm120_determinism_k96(); fig27_w4a8_tma16u4_and_clean_pareto()
    fig28_b300_greenctx_and_ws_morph()
    print("Generated all 29 dark-mode obsidian figures in", OUT)
