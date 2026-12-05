# blackwellsmatter.com

Bare-metal NVIDIA Blackwell (SM120 / SM103a / SM100a / SM121a) research dispatches, empirical silicon laws, and open-source SASS engineering notes.

Live site: **https://blackwellsmatter.com**

## Dispatches

| # | Dispatch | Highlight |
|---|---|---|
| **#001** | [Hitting 25.36 GH/s on RTX 5090](posts/25gh-rtx5090-open-sass.html) | Beating closed-source SM120 Pollard's Kangaroo assembly by **+21.8% live** (`23,130–23,368 MKeys/s`, `25.36 GH/s` cool boost, `0 OPEX`) and **+26.74% iso-clock** on RTX PRO 6000 using [`cubit`](https://github.com/kacper-daftcode/cubit) + [`blackwell-isa`](https://github.com/kacper-daftcode/blackwell-isa). |
| **#002** | [112.5 GB/s PCIe P2P on Consumer RTX 5090](posts/rtx-p2p-gsp-unlock.html) | Bypassing NVIDIA's consumer P2P lockout and nine GSP `ebreak` guards on stock `575–610.x` drivers via [`rtx-p2p`](https://github.com/kacper-daftcode/rtx-p2p) — zero kernel patches, works even with ReBAR off. |
| **#003** | [Mercury: 949 Hidden ptxas Scheduling Knobs](posts/mercury-949-ptxas-knobs.html) | Lock-free, W^X-clean `LD_PRELOAD` out-of-line trampolines exposing all 949 ROT13-obfuscated scheduling knobs inside `ptxas 12.8.93` ([`mercury`](https://github.com/kacper-daftcode/mercury)). |
| **#004** | [SM120 & B300 Bare-Metal MoE Tricks](posts/sm120-sm103-moe-sass-tricks.html) | Hidden `IMAD | SHF = 0.94` dual-ALU subunit pairing, `HMMA Y=1` collapsing 26% intra-quadrant warp skew to `0.02%`, `L2::evict_first` (`UR6:UR7=0x12f00000`) cutting KV L2 eviction by 56%, and SM120 / B300 silicon hazard floors from [`vLLM-Moet`](https://github.com/kacper-daftcode/vLLM-Moet). |

## Open-Source Blackwell Stack

- [`blackwell-isa`](https://github.com/kacper-daftcode/blackwell-isa) — Machine-readable 128-bit SASS ISA databases (164,759 variants, SM120 100.00% measured)
- [`cubit`](https://github.com/kacper-daftcode/cubit) — Standalone Rust SASS assembler, disassembler, register allocator & legality verifier
- [`vLLM-Moet`](https://github.com/kacper-daftcode/vLLM-Moet) — Frontier MoE serving & bare-metal SM120/B300 SASS kernels
- [`rtx-p2p`](https://github.com/kacper-daftcode/rtx-p2p) — Zero-patch PCIe P2P unlock for GeForce RTX 50-series via GSP registry keys
- [`mercury`](https://github.com/kacper-daftcode/mercury) — Thread-safe `LD_PRELOAD` hook for all 949 `ptxas 12.8.93` internal knobs

## Local Preview & Regenerating Figures

```bash
python3 -m http.server 8000
# Open http://localhost:8000/ and http://localhost:8000/card.html?clean=1
```

## License

MIT — see [`LICENSE`](LICENSE).
