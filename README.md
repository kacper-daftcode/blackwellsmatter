# blackwellsmatter.com

Ascetic, bare-metal field notes on NVIDIA Blackwell silicon (`SM120` / `SM103a` / `SM100a` / `SM121a`) — empirical SASS probes, hidden ALU execution port maps, undocumented opcodes, and open-source assemblers.

Live site: **https://blackwellsmatter.com**

## Field Notes

| # | Title | Measured Highlight |
|---|---|---|
| **#012** | [The 1100 W Power-Wall Reality on B300 (NVFP4/NVINT4, −186 W HBM3e & Offline W-ONLY BF13/BF12)](posts/b300-1100w-power-wall-nvint4-and-bf13.html) | Apples-to-apples B300 `1100 W` matrix: full-HBM 8-copy `cuBLASLt NVFP4` hits `6,673 TF` (`4.88×` vs BF16, `2.56×` vs FP8), same-harness SMEM-only `NVINT4` hits `8.85 PF` (`4.73×`) and `2:4` sparse hits `14.61 PF` (`98.8%` peak, `13.5 PF/kW`); direct NVML HBM3e Zero-Plane drops `233.6 → 47.3 W` (`-186.3 W`, `4.94×`); overflow-safe RNE offline `W-ONLY BF13/BF12` delivers `+7.41% / +9.85%` B300 `cuBLAS` and `+3.29% / +4.47%` real 8B E2E Transformer prefill (`5/5`, `0` kernel edits, `KL 0.0024 / 0.0065`). |
| **#011** | [Inside B300's Hidden Execution & Fabric Laws (FFMA2 RF Wall, STTM Cliff, Dual-Die L2 & SM120 Host TMA)](posts/b300-rf-ports-tmem-dualdie-and-pcie-tma.html) | Non-clobbered B300 `FFMA2` 6-read RF-port wall (`3.00 → 2.125 cy` w/ `1× .reuse + yield=1`, `yield=0` nullifies `.reuse` 100%, `FFMA2_R_R_UR_R` hits `2.00 cy` floor `+50.5%`), equal-16KB `STTM.16x256b` `3.24×` & `LDTM.16x256b` `2.78×` cliffs, `tcgen05.cp` `+37.2%` MMA stall, clean zero-atomic SMEM concurrency (`96.3%` / `87.3%` `LDS.128`, `99.6%` `STS.128`, `+0.00%` MMA), symmetric `16.37 TB/s` dual-die L2 (`5.43 TB/s` NV-HBI, `0/3` GreenCtx die isolation), SM120 `52.2 GB/s` Host-RAM TMA & `22.2 GB/s` P2P/Host `UBLKRED`, `1.3 µs` B300 vs `175 µs` SM120 clock ramp, `16/16` 2:4 MUX identity, and `2 MiB` PTE / `≥32 GiB` L2 TLB reach. |
| **#010** | [BF16 Accuracy at FP8 Speed on RTX PRO 6000 / 5090 (SM120 MXINT8, E5M2 6+2 & PCIe P2P Trap)](posts/sm120-mxint8-dcc-and-p2p-trap.html) | SM120-exclusive `0x47e` `MXINT8` (`1,073.7 TF`, `7.76×↓` ΔPPL on `Qwen3.5-0.8B`, `+10.63 dB`, dense-only), register-`Rc` `0x23e F2FP.S2_6` dual-`UE8M0` scale-divide (`28.58 Tvals/s`, `1.52×` vs PTX 9.1, `3.56×` vs SW), full 128B DCC RE + real E2E `Zero-Plane E5M2 6+2` (`2,222 GB/s`, `1.169×`, `0` diffs), and the silent `PCIe P2P + COMP_GENERIC=1` `CUDA 700` trap. |
| **#009** | [B300's Hidden 167.7 TFLOPS QFMA4 Pipe, Native 6-Bit W6A8 & the Cluster=2→4 Cliff](posts/b300-qfma4-w6a8-and-cluster-fabric.html) | Undocumented `QFMA4` (`0x27b`, `167.7 TF`, 3rd concurrent SMSP pipe: `89–90%` `QMUL4/QADD4\|FFMA2`, `57%` `QFMA4\|FFMA2`, `0%` `HFMA2`), native 6-bit `W6A8` (`af=3 E2M3 × bf=2 E3M4`: `4.3966` 800-step eager pretraining, `8,192/8,192` exact decode, `-24.2%` VRAM), official PTX 9.1 `LDTM.STAT.MAXABS` full TMA epilogue (`1.137×` FP8 / `1.184×` NVFP4), `UBLKRED` (`+26%`), `Cluster=2→4` cliff (`12.2 → 9.5 TB/s`), `17.94 PF` 2-CTA sparse `NVINT4`, and fair `512 B` MLA `TMA GATHER4` (`1.000×` vs `LDG+STS`). |
| **#008** | [Free FP9 on B300 (MX-E3M4) & Completing Blackwell's E0M3 Stack](posts/b300-mxe3m4-and-e0m3-fullstack.html) | B300 `MX-E3M4` (`4.48 PF`, `+6.02 dB` / `4×↓` MSE, `3.74×↓` ΔPPL on `Qwen3.5-0.8B` via 1-line `idesc`), B300 `.RS` hardware stochastic rounding live, `12.03 / 4.344 PF` 2:4 sparse `E0M3`, `0x63e` `.H0/.H1` W4A16 (`4.04×`, `0/919k+` bad bits), `NVINT4 + H_16` (`-24.9%` KL), and `UTCOMMA` `K=96` (`9.03 PF`). |
| **#007** | [The Hidden B300 (sm_103a) Execution Map](posts/b300-sm103a-execution-map.html) | `LDTM.16x256b`'s `2.25×` TMEM cliff in DeepGEMM (`435.6` vs `181.8–193.6 B/cy/SM`), `FFMA2 × IMAD/HFMA2` `0%` overlap (`121` hits in FlashMLA), burying `MUFU.EX2.BF16x2` (`-9.86%` E2E FA4, `0/15`), 36-kernel SASS audit, causal 148-SM PoC (`1.1235×` FA4, `4.04×` `CREDUX`, `1.78×` FP8), `64 MiB` L2 cliff, and `+28.6%` RFO bypass. |
| **#006** | [Breaking Blackwell's Physical GDDR7 & HBM3e Walls (Zero-Plane 12+4)](posts/zero-plane-bf16-hardware-compression.html) | Reverse-engineered 4-tier Blackwell L2-ROP DCC (`COMP_GENERIC=1`), beating `cuBLAS` BF16 `28/28` on SM120 at `2,580 GB/s` (`+33%` past `1.94 TB/s` GDDR7, `0` bit diffs, `0 B` VRAM), KV-cache `1.11×` W / `1.23×` R, FP32 AdamW `v` `2,545 GB/s`, B300 TMA `7,944 GB/s`, and honest `UTCHMMA` boundary. |
| **#005** | [The Hidden SM120 Execution Map](posts/sm120-alu-subunits.html) | `IMAD \| SHF = 0.94` near dual-issue vs `0.50` `IMAD \| HFMA2`, `HMMA \| QMMA.SF = 0.70` tensor overlap (`0.997` `DMMA`, `0.025` plain `QMMA`), `HMMA Y=1` collapsing 26% skew to `0.02%`, and RTX 5090 100-op chain latencies. |
| **#004** | [The Blackwell ISA Bestiary](posts/gb202-undocumented-silicon.html) | Undocumented `E3M4` FP8 (type code `2`, `0x7F/0xFF=NaN`, max `30.0`, 256/256 + errata 2026-12-07), `OMMA.SF` 256-byte sweep (`144/256`, undoc `UE8M0.4X`), `QADD4`/`QMUL4`/`CREDUX`/`FHADD`/`TTU*`/`SPARSIFY`, 132 unlisted live opcodes, B300 `CS2R` silent pair-write, `HMMA` BF16 `a1↔a2` swap, and `L2::evict_first` MoE cubins. |
| **#003** | [Hitting 25.36 GH/s on RTX 5090](posts/25gh-rtx5090-open-sass.html) | Beating closed-source SM120 Pollard's Kangaroo assembly by **+21.8% live** (`23,130–23,368 MKeys/s`, `25.36 GH/s` cool boost, `0 OPEX`) and **+26.74% iso-clock** on RTX PRO 6000 using `cubit` + `blackwell-isa`. |
| **#002** | [112.5 GB/s PCIe P2P on Consumer RTX 5090](posts/rtx-p2p-gsp-unlock.html) | Zero-patch PCIe peer-to-peer DMA on stock `575–610.x` drivers via `RMDisableFeatureDisablement=1` (`rtx-p2p`), works even with ReBAR off. |
| **#001** | [Mercury: 949 Hidden ptxas Scheduling Knobs](posts/mercury-949-ptxas-knobs.html) | Lock-free, W^X-clean `LD_PRELOAD` out-of-line trampolines exposing all 949 ROT13-obfuscated knobs inside `ptxas 12.8.93` (`mercury`). |

## Open-Source Stack

- [`blackwell-isa`](https://github.com/kacper-daftcode/blackwell-isa) · [`cubit`](https://github.com/kacper-daftcode/cubit) · [`kangaroo-sm120`](https://github.com/kacper-daftcode/kangaroo-sm120) · [`vLLM-Moet`](https://github.com/kacper-daftcode/vLLM-Moet) · [`rtx-p2p`](https://github.com/kacper-daftcode/rtx-p2p) · [`mercury`](https://github.com/kacper-daftcode/mercury)

## Design

Hand-written HTML, no build step. The whole look is `assets/style.css`, `assets/site.js` and the self-hosted fonts in `assets/fonts/` (OFL subsets, see the `LICENSE.txt` there). The `/v1`–`/v3` explorations and their `design/` generator are gone: the chosen one (v2, the data sheet) is this stylesheet now.

- **New note:** copy an existing `posts/*.html`. Keep both `<head>` lines (`style.css` and `site.js` — the script builds the contents rail from the note's `<h2>`s) and the `<!--email_off-->` … `<!--/email_off-->` pair around the body, which stops Cloudflare from rewriting tokens like `ULP@1.0` as e-mail addresses.
- **Changing the design:** Cloudflare lets browsers keep CSS and JS for four hours, so after editing `style.css` or `site.js` bump the `?v=` on both asset URLs in every page.
- **Figures:** `gen_assets.py` draws them light-on-dark and the stylesheet flips them to ink on paper. A chart that is already dark-on-light opts out with `<img class="light">`.
- **Cards:** `card.html?card=N&clean=1` gives a chrome-free 16:9 frame for screenshots.

## License

MIT — see [`LICENSE`](LICENSE).
