# Operator notes

`README.md` beside this file is `strata bench run`'s own output, unmodified. These notes add what the protocol does not
record.

## Machine

- Acemagic Tank 03 mini PC, Intel Core i9-12900H, 30 GB RAM, Ubuntu 24.04.
- The driver names the GPU `NVIDIA GeForce RTX 4060`, 8 GB. The owner states it is the laptop variant of the chip in a mini
  PC. What `nvidia-smi` reports: power limit 120 W (minimum 90 W, maximum 120 W, default 120 W); the card was at 2,760 MHz
  when the run started. Clocks and power draw were not logged during the run, so throttling is not measured.
- The GPU runs nothing else; the run started on a card with 12 MiB in use.

## Engine and run config

- `strata-poly` built from source at the `v0.2.20-poly.14` tag (`88dcc0ab`) for CUDA architecture 89
  (`cmake --preset cuda-compile -DCMAKE_CUDA_ARCHITECTURES=89`), inside the `faster-llm-poc:dgpu` container (CUDA 13.4).
  The benchmark ran in the same container with the host driver 580.196.07. The report's "release build" means the tagged
  source, not the ready-made package.
- The run config is the best-performing one found on this PC (the flags are in [config.json](config.json) and in the
  report's track line): `--max-context 262144 --kv q8_0 --threads 8 --vram-reserve-mib 384 --vram-pool
  --ram-experts-mib -1 --stage-next 1 --draft-cache-boost 4 --kv-block-cache --kv-block-stage-above 128000 --ple-direct`,
  with `STRATA_IO_THREADS=64`. It is not the `setup.py` default, so the track is **custom**.
- 2,819 of 10,496 routed experts were in VRAM; the other 8,307 in 13.4 GiB of pinned memory; loaded in 18.8 s. MTP window 8.
- `terminal/COMMIT` was added in the checkout (the tag's commit) so the runner could read the commit, as in #639 and #673.
  Nothing else was changed in the tree. That file is not part of this PR.

## The model file

`Qwen4-35B-A3B-UD-IQ4_XS` (unsloth) with a **replaced MTP head**: shard 1 is the original with the blk.40 draft head
swapped for a newer one, so its hash (in the report) matches no published file. Shard 2 is unchanged. The quantization
repository's revision and the source revision were not recorded (`not measured`). The drafts the engine kept were 253 of
369, 297 of 364 and 309 of 394 in the first three performance requests (engine log).

## Sanity checks: 11 of 12

The one failure, R4, is a correct answer wrapped in a code fence: the final answer is
`` ```json {"north": "N-124", "south": "S-875"} ``` ``. The same pattern is behind the I2 and R4 failures in #639 and #673.

## Things in the report that look odd

- The README's OS line reads `<user> 24.04.4 LTS`: the runner's redaction replaced the word `Ubuntu` (the OS is Ubuntu
  24.04.4 LTS, as `results.json` says). It was left as written.
- The performance requests all reached the 512-token cap while reasoning, so the decode figures are over reasoning tokens.
- Prefix reuse and a warm expert cache are part of the numbers (see the report's limitations).
- One run only. A single freshly loaded engine, no repeat of the whole run.
