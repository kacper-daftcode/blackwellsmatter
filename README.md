# blackwellsmatter.com

Ascetic, bare-metal field notes on NVIDIA Blackwell silicon (`SM120` / `SM103a` / `SM100a` / `SM121a`) — empirical SASS probes, hidden ALU execution port maps, undocumented opcodes, and open-source assemblers.

Live site: **https://blackwellsmatter.com**

## Field Notes

| # | Title | Measured Highlight |
|---|---|---|
| **#005** | [The Hidden SM120 Execution Map](posts/sm120-alu-subunits.html) | `IMAD \| SHF = 0.94` near dual-issue vs `0.50` `IMAD \| HFMA2`, `HMMA \| QMMA.SF = 0.70` tensor overlap (`0.997` `DMMA`, `0.025` plain `QMMA`), `HMMA Y=1` collapsing 26% skew to `0.02%`, and RTX 5090 100-op chain latencies. |
| **#004** | [The Blackwell ISA Bestiary](posts/gb202-undocumented-silicon.html) | Undocumented `E3M4` FP8 (type code `2`, 36/36 on RTX 5090), `OMMA.SF` 256-byte sweep (`144/256`, undoc `UE8M0.4X`), `QADD4`/`QMUL4`/`CREDUX`/`FHADD`/`TTU*`/`SPARSIFY`, 132 unlisted live opcodes, B300 `CS2R` silent pair-write, `HMMA` BF16 `a1↔a2` swap, and `L2::evict_first` MoE cubins. |
| **#003** | [Hitting 25.36 GH/s on RTX 5090](posts/25gh-rtx5090-open-sass.html) | Beating closed-source SM120 Pollard's Kangaroo assembly by **+21.8% live** (`23,130–23,368 MKeys/s`, `25.36 GH/s` cool boost, `0 OPEX`) and **+26.74% iso-clock** on RTX PRO 6000 using `cubit` + `blackwell-isa`. |
| **#002** | [112.5 GB/s PCIe P2P on Consumer RTX 5090](posts/rtx-p2p-gsp-unlock.html) | Zero-patch PCIe peer-to-peer DMA on stock `575–610.x` drivers via `RMDisableFeatureDisablement=1` (`rtx-p2p`), works even with ReBAR off. |
| **#001** | [Mercury: 949 Hidden ptxas Scheduling Knobs](posts/mercury-949-ptxas-knobs.html) | Lock-free, W^X-clean `LD_PRELOAD` out-of-line trampolines exposing all 949 ROT13-obfuscated knobs inside `ptxas 12.8.93` (`mercury`). |

## Open-Source Stack

- [`blackwell-isa`](https://github.com/kacper-daftcode/blackwell-isa) · [`cubit`](https://github.com/kacper-daftcode/cubit) · [`vLLM-Moet`](https://github.com/kacper-daftcode/vLLM-Moet) · [`rtx-p2p`](https://github.com/kacper-daftcode/rtx-p2p) · [`mercury`](https://github.com/kacper-daftcode/mercury)

## License

MIT — see [`LICENSE`](LICENSE).
