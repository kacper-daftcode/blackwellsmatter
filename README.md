# blackwellsmatter.com

Ascetic, bare-metal field notes on NVIDIA Blackwell silicon (`SM120` / `SM103a` / `SM100a` / `SM121a`) — empirical SASS probes, hidden ALU execution port maps, undocumented opcodes, and open-source assemblers.

Live site: **https://blackwellsmatter.com**

## Field Notes

| # | Title | Measured Highlight |
|---|---|---|
| **#005** | [The Hidden SM120 ALU Subunit Map](posts/sm120-alu-subunits.html) | `IMAD \| SHF = 0.94` near dual-issue vs `0.50` `IMAD \| HFMA2`, `HMMA Y=1` collapsing 26% intra-quadrant skew to `0.02%`, and RTX 5090 100-op serial chain latencies (`4.22 cy` ALU → `18.37 cy` FP64). |
| **#004** | [Inside Undocumented GB202 & B300 Silicon](posts/gb202-undocumented-silicon.html) | Exhaustive 256-value `OMMA.SF` sweep (`144/256` valid, undocumented `UE8M0.4X`), 8 unlisted `0x200` opcodes, `LDCU.256` `Xid 13` trap, `ISETP.GE + QMMA` crash, 573+633 silicon hazard laws, and GLM-5.3 `ws8-v3` (`6,023 tok/s`) + `m8_l2ef` (`-56%` KV L2 eviction). |
| **#003** | [Hitting 25.36 GH/s on RTX 5090](posts/25gh-rtx5090-open-sass.html) | Beating closed-source SM120 Pollard's Kangaroo assembly by **+21.8% live** (`23,130–23,368 MKeys/s`, `25.36 GH/s` cool boost, `0 OPEX`) and **+26.74% iso-clock** on RTX PRO 6000 using `cubit` + `blackwell-isa`. |
| **#002** | [112.5 GB/s PCIe P2P on Consumer RTX 5090](posts/rtx-p2p-gsp-unlock.html) | Zero-patch PCIe peer-to-peer DMA on stock `575–610.x` drivers via `RMDisableFeatureDisablement=1` (`rtx-p2p`), works even with ReBAR off. |
| **#001** | [Mercury: 949 Hidden ptxas Scheduling Knobs](posts/mercury-949-ptxas-knobs.html) | Lock-free, W^X-clean `LD_PRELOAD` out-of-line trampolines exposing all 949 ROT13-obfuscated knobs inside `ptxas 12.8.93` (`mercury`). |

## Open-Source Stack

- [`blackwell-isa`](https://github.com/kacper-daftcode/blackwell-isa) · [`cubit`](https://github.com/kacper-daftcode/cubit) · [`vLLM-Moet`](https://github.com/kacper-daftcode/vLLM-Moet) · [`rtx-p2p`](https://github.com/kacper-daftcode/rtx-p2p) · [`mercury`](https://github.com/kacper-daftcode/mercury)

## License

MIT — see [`LICENSE`](LICENSE).
