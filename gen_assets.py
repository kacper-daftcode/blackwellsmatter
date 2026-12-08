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
    "font.sans-serif": ["Noto Sans", "DejaVu Sans"],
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

    # Panel A: SM120 ALU Subunit Pairing Throughput (RTX PRO 6000 @ 1680 MHz, 16w)
    labels = [
        "Any single class\n(IMAD/HFMA2/LOP3/SHF)",
        "Within Class A\n(IMAD | HFMA2)",
        "Within Port B/S\n(LOP3 | PRMT / SHF)",
        "2:1 B-heavy\n(33:0:67 stream)",
        "Class A | B\n(IMAD | LOP3/PRMT)",
        "MUL1 3-bit down\n(48:36:17 ucb3)",
        "Class A | S\n(IMAD | SHF/SGXT)",
    ]
    vals = [0.50, 0.50, 0.50, 0.576, 0.66, 0.745, 0.94]
    cols = [RC_C, RC_C, RC_C, AMBER, S10_C, INDIGO, EM_C]
    y = np.arange(len(labels))
    bars = ax1.barh(y, vals, height=0.62, color=cols, edgecolor=BG, linewidth=0.8)
    ax1.axvline(0.50, color=MUTED, linestyle="--", linewidth=0.9, alpha=0.6)
    ax1.axvline(1.00, color=EM_HI, linestyle=":", linewidth=0.9, alpha=0.5)
    for b, v in zip(bars, vals):
        ax1.text(v + 0.015, b.get_y() + b.get_height()/2, f"{v:.2f}" if v in (0.50, 0.66, 0.94) else f"{v:.3f}",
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

    # Panel B: B300 vs SM120 SMSP Port Overlap Map (key deltas)
    pairs = [
        "IMAD | LOP3\n(Port A | B)",
        "IMAD | SHF\n(Port A | S)",
        "FFMA2 | MUFU.EX2\n(B300 Softmax)",
        "FFMA2 × IMAD/HFMA2\n(B300 Serialization!)",
    ]
    y2 = np.arange(len(pairs))
    b300_vals = [0.94, 0.923, 1.85, 0.03]
    sm120_vals = [0.66, 0.94, 0.0, 0.0]

    h2 = 0.34
    ax2.barh(y2[:2] - h2/2, b300_vals[:2],  h2, color=EM_C, edgecolor=BG, lw=0.8, label="B300 (sm_103a)")
    ax2.barh(y2[:2] + h2/2, sm120_vals[:2], h2, color=RC_C, edgecolor=BG, lw=0.8, label="SM120 (Note #005)")
    ax2.barh(y2[2], b300_vals[2], height=0.52, color=S10_C, edgecolor=BG, lw=0.8, label="B300 FFMA2 Softmax (×)")
    ax2.barh(y2[3], b300_vals[3], height=0.52, color=CORAL, edgecolor=BG, lw=0.8, label="B300 0% Overlap Trap")

    ax2.text(0.97, y2[0] - h2/2, "0.94 (near dual-issue!)", va="center", fontsize=7.2, fontweight="bold", color=EM_HI)
    ax2.text(0.69, y2[0] + h2/2, "0.66 (SM120)", va="center", fontsize=7.0, color=MUTED)
    ax2.text(0.95, y2[1] - h2/2, "0.923", va="center", fontsize=7.2, fontweight="bold", color=EM_HI)
    ax2.text(0.97, y2[1] + h2/2, "0.94 (SM120)", va="center", fontsize=7.0, color=MUTED)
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

    # Panel A: B300 Symmetric Equal-Block L2 & NV-HBI Bandwidth (N=512 1-KiB blks, exact 4 CTA/SM)
    pats = [
        "ALL (148 SM) -> 50/50 BOTH",
        "ALL (148 SM) -> Die1 ONLY",
        "ALL (148 SM) -> Die0 ONLY",
        "Die1 (76 SM) -> 50/50 BOTH",
        "Die0 (72 SM) -> 50/50 BOTH",
        "Die1 (76 SM) -> Die1 LOCAL",
        "Die1 (76 SM) -> Die0 NV-HBI",
        "Die0 (72 SM) -> Die0 LOCAL",
        "Die0 (72 SM) -> Die1 NV-HBI",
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

    ax1.text(14.0, 6.75, "cuGreenCtxCreate (CUDA 13.3):\n0/3 flags isolate Die0 vs Die1!\n0x0 / 0x1 / 0x2 all mix dies\n(closest: 0x2 P1 = D0:2, D1:38)",
             fontsize=6.4, fontweight="bold", color="#FCA5A5", va="center",
             bbox=dict(boxstyle="round,pad=0.30", facecolor="#220A0A", edgecolor=CORAL, lw=0.9))

    ax1.set_yticks(y); ax1.set_yticklabels(pats, fontsize=6.85, fontweight="bold", color=INK)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 24.5)
    ax1.set_xlabel("Aggregate L2 Bandwidth (TB/s · 0.5 MiB L2-resident, exact 4 CTA/SM)")
    ax1.set_title("A. B300 Dual-Die Symmetric L2 & NV-HBI (1 KiB Homing)", pad=12, fontsize=9.2)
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
    print("Generated all 21 dark-mode obsidian figures in", OUT)
