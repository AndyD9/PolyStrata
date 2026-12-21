# RX 6750 XT (gfx1031), Windows: the GPU doorbell for Qwen4

Measured on 2026-12-21 on one PC. The doorbell makes answers about 40% faster to write on this card. This fork
turns it on by default for gfx1031 under Windows. Nothing else changes.

## What was measured

- **PC:** Radeon RX 6750 XT 12 GB (gfx1031, RDNA2), Ryzen 7 5800X, 32 GB of RAM, Windows 11.
- **Engine:** `strata-poly` 0.1.66 (PolyStrata v0.2.20-poly.16), compiled here for gfx1031 with AMD's TheRock wheels,
  ROCm 10.2.0a20260930.
- **Model:** Qwen4-35B-A3B Uncensored v6 IQ3_S-GSQ, one GGUF file, embedded MTP draft block.
- **Settings:** `--max-context 32768 --vram-reserve-mib 960 --kv-whole`, the expert profile setup wrote. About 3,380 of
  the 10,496 routed experts were in VRAM (a third); the desktop and other programs held about 2.2 GB of the card.

## What the doorbell is

Without it, the host waits for the card once a layer (40 times a token) to read the router's choice and start the
experts. With it (`STRATA_QWEN4_BELL=1` and `STRATA_POLY_BELL_MULTI=1`), the card routes, and it rings the host only
for the experts that are not in VRAM. Upstream has it on by default on NVIDIA and opt-in on AMD.

## Results

Direct engine runs (`--tokens`, a 2,011-token prompt, 200 tokens written, greedy, `STRATA_FREEZE_EXPERTS=1`), four
runs each, taken in turn. Median, with the lowest and highest run:

| Engine | Prompt read, tok/s | Answer written, tok/s |
|---|---|---|
| Before the change | 390.6 (388-395) | 42.5 (41.0-44.7) |
| After, default | 392.1 (390-395) | 59.7 (56.9-63.7), **+40%** |
| After, `STRATA_QWEN4_BELL=0 STRATA_POLY_BELL_MULTI=0` | 392.6 (390-394) | 42.3 (40.2-44.4) |
| Before the change, both variables set to 1 | 386.9 (386-394) | 60.2 (56.9-65.5) |

Through the server (`/v1/chat/completions`, greedy), the same engine with and without the two variables:

| | Without | With |
|---|---|---|
| Answer written, median of 6 answers of 100 tokens or more | 41.0 tok/s | 58.6 tok/s (**+43%**) |
| Prompt read, median of 10 prompts of 1,000 tokens or more | 625 tok/s | 630 tok/s |
| `tools/needle_bench.py --lengths 4k,16k,30k --depths 10,50,90` | 9 of 9 found | 9 of 9 found |
| Four short exact tasks | 3 of 4 | 3 of 4 (the same three) |
| A fact recalled after three turns | yes | yes |
| A 1,500-token answer | finished | finished |

Other findings of the same day (three runs each: `profile.json`, `switches.json` and `doorbell-combinations.json`):

- `STRATA_QWEN4_BELL=1` alone: 50.8 tok/s against 43.9 (+16%). The multi-row doorbell brings the rest.
- No drafting (`--no-draft --lookup 0 --window 1`): 60.2 tok/s with the doorbell against 42.3 without.
- `STRATA_POLY_FULL_GRAPH=1`, `STRATA_POLY_TREE=1`, `STRATA_POLY_ASYNC_RETURN=1`, `STRATA_POLY_GR_FUSED=1`,
  `--draft-screen`, `--draft-head-q4`: no change beyond the spread between runs (about 6%).
- `STRATA_POLY_MOE_FUSED=1`: slower in two runs of three (40.1, 40.4 and 48.5 tok/s against 45.1 to 49.1).
- `--threads 15`: 20.0 tok/s against 46.3 with the default 11. `--threads 8`: 49.0.

## Are the answers the same?

Not bit for bit. With the same tokens forced on both paths (`--follow`, `--top-probs 5`, 150 steps, the VRAM budget
pinned with `--max-vram-mib 6500` so that both hold the same 2,378 experts):

- The path without the doorbell run twice: identical (0 difference).
- With the doorbell: the most likely token was the same in 139 of 150 steps (a 21-token prompt) and 146 of 150
  (the 2,011-token prompt); the mean difference of a listed probability was 0.019 and 0.009.

Two runs without the doorbell that hold a few experts more or less in VRAM differ by as much (0.015 and 0.009, the
same token in 146 and 142 of 150 steps). So the difference is of the size the engine already shows when an expert
moves between the card and the CPU. Upstream's own test (`poly_regression_test`, 13a to 13d) was not built or run
here.

## Limits

- One card, one PC, one model file, one day. gfx1030, gfx1032 and Linux were not run: they keep upstream's default.
- The quality checks are small (9 needles, 4 tasks, one conversation). No KL or perplexity run.
- `--batch`, `--layer-split`, `--kv-block-cache`, BasinKV and contexts above 32K were not run with the doorbell.
- The longest run with it was one server session of about 25 minutes.
