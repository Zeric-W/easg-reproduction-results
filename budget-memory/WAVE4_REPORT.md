# Wave 4 · Carry-aware thinking for banana pick-and-place 1.1.3

**W4_C led with 2/3 placements and 3/3 lifts.** No Wave 4 condition met the joint target of at least one physical success in three seeds and a worst observed episode of at most 120 s. There were **8/9 lifts, 3/9 placements and 3/9 successes**. 0/9 episodes finished within 120 s. The scorer rejected 2 completion declarations.

The fastest episode was W4_C seed 1042 at 138.94 s (success). Across all 15 policies, only W4_C was on the success versus mean-wall-time frontier with 2/3 successes and a worst time of 241.20 s.

The closest qualifying carry was **W4_B seed 42**. It came within 4.08 cm of the plate center on turn 18. Terminal containment was 100.00% against a 75% threshold. The scorer confirmed placement and a qualifying lift.

| Policy | Success /3 | Lift /3 | Place /3 | Mean turns | Mean held gap cm | Inference s | Other s | Mean wall s | Best s | Worst s | ≤120 /3 | Success ≤120 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_A | 0 | 2 | 0 | 26 | 22.99 | 107.91 | 121.70 | 229.61 | 198.45 | 258.22 | 0 | 0 |
| W4_B | 1 | 3 | 1 | 22.33 | 9.49 | 101.11 | 99.37 | 200.49 | 148.79 | 260.97 | 0 | 0 |
| W4_C | 2 | 3 | 2 | 21.67 | 14.17 | 95.74 | 86.24 | 181.98 | 138.94 | 241.20 | 0 | 0 |

### Successful placements

| Policy | Seed | First lift s | Held gap cm | Inside | Turns | TTFT total s | Decode s | Inference s | Sim s | Wall s | Over 120 s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_C | 1042 | 44.03 | 4.38 | 100.00% | 18 | 6.17 | 65.12 | 71.31 | 67.63 | 138.94 | 18.94 |
| W4_C | 2042 | 49.21 | 8.71 | 98.47% | 19 | 6.63 | 71.36 | 78.02 | 87.78 | 165.80 | 45.80 |
| W4_B | 42 | 47.50 | 4.08 | 100.00% | 21 | 9.01 | 95.49 | 104.53 | 87.16 | 191.69 | 71.69 |

## What separated the three policies

### W4_C seed 1042 came closest to 120 seconds

It lifted on turn 6 after 44.03 s. All eight lateral moves with a qualifying lift at both endpoints brought the banana closer. It opened on turn 17 at 4.38 cm and finished with full containment. There were no stationary repeats or execution errors. The last 94.90 s after the lift still took the episode **18.94 s over budget**.

With 67.63 s of non-inference work fixed, inference would have to fall from 71.31 s to **52.37 s** (2.91 s/turn). With the same decoded tokens, TTFT and stream tail, that requires 117.8 decode tokens/s versus 83.5 observed. Even eliminating every host and image cost outside world calls would leave 129.40 s. This is a lower bound for that specific optimization, assuming unchanged actions and timing elsewhere.

### W4_A reduced cap pressure but still missed placement

Relative to W3_C, A reduced near-cap holding turns from 22/28 to 2/16 and reversals from 6/10 to 0/5 adjacent pairs. Both policies lifted twice and placed zero times. A had 22 joint failures versus 15 for W3_C. On seed 2042 it reached 16.57 cm while qualifying, lost the lift on turn 13 and later declared completion without release. Increasing the carry budget alone did not resolve placement in this sample.

### W4_B lifted on all three seeds

On seed 42, W4_B lifted by turn 6 in 47.50 s. It reached 4.08 cm while held and 100.00% containment after release. The 191.69 s episode was 2.08× as fast as the original front32 success on the same seed. All four moves on turns 11–14 used 639 of 640 reasoning tokens, yet every one reduced the gap. It fell from 25.78 to 13.16 cm. On seed 2042, the last qualifying lift sample was on turn 12, and the episode ended without release or support. The third seed, 1042, ended after an early release.

### W4_C placed on seed 2042

W4_C lifted by turn 7 (49.21 s), opened on turn 18 and finished in **165.80 s**. Final containment was **98.47%**, with support, release and low terminal speed. This was 2.40× as fast as the 398.44 s front32 success on seed 42. The successful seeds differ.

The table aligns the same numbered turns. Each row reports the last telemetry sample at or before the end of the turn. Poses and commanded axes can diverge across trajectories.

| Turn | W3_C used / cap | W3_C gap cm | W4_C used / cap | W4_C requested XYZ | W4_C gap cm | W4_C infer s | W4_C other s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 9 | 191/192 | 27.20 | 340/512 | -0.50, -0.70, +0.00 | 27.30 | 5.27 | 5.80 |
| 10 | 418/512 | 23.37 | 344/512 | -0.70, +0.00, -0.71 | 25.26 | 5.26 | 5.11 |
| 11 | 191/192 | 23.43 | 511/512 | +0.00, +0.00, -1.00 | 25.25 | 7.31 | 4.30 |
| 12 | 191/192 | 19.60 | 263/512 | -0.70, +0.70, +0.00 | 25.67 | 4.29 | 4.58 |
| 13 | 191/192 | 20.37 | 135/512 | -0.50, -0.70, +0.00 | 21.84 | 2.57 | 5.45 |
| 14 | 191/192 | 24.44 | 220/512 | -0.70, -0.70, +0.00 | 18.09 | 3.51 | 4.65 |
| 15 | 191/192 | 24.44 | 511/512 | -0.70, -0.70, +0.00 | 14.40 | 7.27 | 4.69 |
| 16 | 191/192 | 24.44 | 511/512 | +0.20, -0.85, +0.50 | 12.47 | 7.61 | 5.23 |
| 17 | 191/192 | 26.95 | 485/512 | -0.60, -0.75, +0.00 | 8.71 | 7.27 | 5.00 |
| 18 | 191/192 | 26.95 | 92/512 | +0.00, +0.00, +0.00 | 8.74 | 2.14 | 8.79 |

W4_C cut the gap from 25.67 to 8.71 cm between the ends of turns 12 and 17. It still changed lateral signs and reached 511 reasoning tokens on turns 15 and 16. Both moves reduced the gap. W4_B seed 1042 also achieved a sustained carry. It opened on turn 17 at a gap of 11.45 cm, and declared completion with 63.27% containment, below the required 75%.

### Seed 42 exposed a different carry failure

W4_C lifted by turn 7 on all three seeds. On seed 42, **all 12 lateral candidate moves with a qualifying lift at both endpoints increased the gap by over 0.5 cm**. The first four (turns 9–12) used 316, 152, 105, 371 reasoning tokens respectively out of 512. Each requested positive X and positive Y. The gap grew from 29.45 to 50.59 cm before the turn-13 open command. It ended at 88.64 cm in the sampled trace. This failure occurred without a sign reversal or a near-cap finish on those four turns. The evidence supports checking visual progress after each lateral move. Consistent signs alone are a poor proxy for progress.

### The 120-second budget for W4_C seed 2042

The success had zero no-ops and zero execution errors. It spent **78.02 s in inference** (6.63 s TTFT, 71.36 s decode and 0.027 s stream tail) and **87.78 s outside inference** (75.07 s in world calls, 12.71 s elsewhere). Even removing all other work outside inference and world calls leaves 153.09 s. The execution averaged 4.62 non-inference seconds per turn, higher than the W3_C average.

At fixed simulator time, the model would have **32.22 s total or 1.70 s/turn**. Holding TTFT, tail and the 5844 decoded tokens fixed would require 228.6 decode tokens/s versus 81.9 observed. At the observed decode rate, holding non-reasoning output length fixed would leave roughly 61 reasoning tokens per turn versus 258 measured. This arithmetic assumes unchanged actions. It is not a predicted outcome of applying a shorter cap.

## Wave 4 trials

| Policy | Seed | GPU | Success | Lift | Place | Turns | No-ops | Parse | Joint | IK | Cache | TTFT s | Reason tokens | Inference s | Sim s | Wall s | ≤120 | Launch to score s | Exit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_A | 42 | 0 | 0 | 1 | 0 | 28 | 0 | 0 | 1 | 0 | 87.2% | 0.372 | 201.79 | 99.10 | 99.35 | 198.45 | 0 | 244.85 | step_limit |
| W4_A | 1042 | 0 | 0 | 0 | 0 | 28 | 1 | 0 | 15 | 0 | 87.2% | 0.381 | 295.25 | 131.33 | 126.89 | 258.22 | 0 | 301.45 | step_limit |
| W4_A | 2042 | 0 | 0 | 1 | 0 | 22 | 2 | 0 | 6 | 0 | 84.1% | 0.347 | 261.77 | 93.31 | 138.86 | 232.16 | 0 | 271.80 | model_declared_done |
| W4_B | 42 | 2 | 1 | 1 | 1 | 21 | 0 | 0 | 0 | 0 | 86.1% | 0.429 | 318.29 | 104.53 | 87.16 | 191.69 | 0 | 230.58 | model_declared_done |
| W4_B | 1042 | 2 | 0 | 1 | 0 | 18 | 0 | 0 | 0 | 0 | 83.5% | 0.398 | 251.83 | 75.72 | 73.07 | 148.79 | 0 | 196.16 | model_declared_done |
| W4_B | 2042 | 2 | 0 | 1 | 0 | 28 | 0 | 0 | 1 | 0 | 89.2% | 0.464 | 263.21 | 123.08 | 137.89 | 260.97 | 0 | 301.88 | step_limit |
| W4_C | 42 | 0 | 0 | 1 | 0 | 28 | 0 | 0 | 1 | 0 | 86.7% | 0.401 | 311.18 | 137.88 | 103.32 | 241.20 | 0 | 280.11 | step_limit |
| W4_C | 1042 | 2 | 1 | 1 | 1 | 18 | 0 | 0 | 0 | 0 | 80.1% | 0.343 | 252.72 | 71.31 | 67.63 | 138.94 | 0 | 177.56 | model_declared_done |
| W4_C | 2042 | 2 | 1 | 1 | 1 | 19 | 0 | 0 | 0 | 0 | 80.7% | 0.349 | 258.00 | 78.02 | 87.78 | 165.80 | 0 | 208.97 | model_declared_done |

Wall time runs from the first observation through loop exit. Sim is wall minus streamed inference, including observation preparation and host work. Launch to score also includes Isaac startup, terminal capture and scoring. Time to lift sums whole turns through the first qualifying sample’s turn. After-lift time sums later turns. Both omit bookkeeping between turns.

| Policy | Seed | First lift turn | To lift s | After lift s | Peak held cm | Closest held cm | Best turn | Open turn | Gap before open cm | Final gap cm | Inside fraction | Inside | Supported | Released | Quiet |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_A | 42 | 26 | 184.39 | 14.04 | 1.10 | 29.41 | 26 | — | — | 29.54 | 0.00% | 0 | 1 | 0 | 1 |
| W4_A | 1042 | — | — | — | — | — | — | — | — | 26.22 | 0.00% | 0 | 1 | 1 | 1 |
| W4_A | 2042 | 8 | 52.18 | 179.97 | 2.51 | 16.57 | 13 | — | — | 12.68 | 14.02% | 0 | 1 | 0 | 1 |
| W4_B | 42 | 6 | 47.50 | 144.18 | 19.28 | 4.08 | 18 | 20 | 5.17 | 5.74 | 100.00% | 1 | 1 | 1 | 1 |
| W4_B | 1042 | 6 | 47.52 | 101.26 | 7.37 | 11.45 | 17 | 17 | 11.45 | 10.58 | 63.27% | 0 | 1 | 1 | 1 |
| W4_B | 2042 | 7 | 49.36 | 211.58 | 4.12 | 12.96 | 12 | — | — | 14.04 | 12.75% | 0 | 0 | 0 | 1 |
| W4_C | 42 | 7 | 51.71 | 189.47 | 16.13 | 29.42 | 8 | 13 | 50.59 | 88.64 | 0.00% | 0 | 0 | 0 | 0 |
| W4_C | 1042 | 6 | 44.03 | 94.90 | 10.82 | 4.38 | 16 | 17 | 4.38 | 5.08 | 100.00% | 1 | 1 | 1 | 1 |
| W4_C | 2042 | 7 | 49.21 | 116.57 | 13.13 | 8.71 | 17 | 18 | 8.71 | 8.74 | 98.47% | 1 | 1 | 1 | 1 |

Closest held gap is the minimum XY distance from the banana reference point to the plate center across all qualifying lift samples. A dash means there was no qualifying measurement. Policy means include only lifted episodes. Open turn is the first request ≥0.90 on a holding-candidate turn after a qualifying lift. Gap before opening uses the latest sample at or before that turn’s start. The mesh containment test accounts for orientation and shape, so a small gap alone cannot establish placement.

## What changed during carry

W3_C reached the last token or the penultimate token of its thinking budget on **22/28** holding-candidate turns. Wave 4 assigned a high cap on **94/94** such turns. **16/94** came that close to the cap and **64/94** used more than 192 reasoning tokens. The observable trigger coincided with bilateral contact at the preceding sample on 86/94 turns.

| Policy | Candidates | High cap | Near cap | Used >192 | Reason tokens | Infer s/turn | Bilateral | Already lifted | No-op | Error | Positive Z | X/Y reversals / pairs | Reversals near cap | Worse / lifted moves |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_C | 28 | 3 | 22 | 2 | 196.21 | 3.59 | 23 | 17 | 5 | 5 | 9 | 6/10 | 6 | 6/9 |
| W4_A | 16 | 16 | 2 | 9 | 296.12 | 4.60 | 12 | 6 | 2 | 3 | 3 | 0/5 | 0 | 0/3 |
| W4_B | 34 | 34 | 4 | 21 | 308.44 | 4.89 | 34 | 31 | 0 | 0 | 5 | 1/21 | 0 | 1/23 |
| W4_C | 44 | 44 | 10 | 34 | 315.34 | 4.90 | 40 | 39 | 0 | 0 | 1 | 3/20 | 1 | 12/28 |

Near cap means reported reasoning tokens ≥ budget − 1. It is a proxy for possible forced closure. A positive Z translation can be an intentional descent. A reversal means a strict sign change of either X or Y between adjacent lateral requests that both met the candidate rule. A reversal may correct an earlier mistake. The last column counts increases in gap over 0.5 cm among lateral candidate moves with qualifying lift at both sampled endpoints. Endpoints use the previous 15 Hz sample, at most seven 120 Hz ticks earlier.

W3_C had 6/10 reversals, with 6 near the cap. Wave 4 had 4/46 reversals, with 1 near the cap. Of the Wave 4 reversals, 1 increased the gap by more than 0.5 cm. These are conditional counts from different trajectories, so they cannot establish that truncation caused a given sign change.

On W3_C seeds 42 and 2042, three of eight approach turns 2–5 also reached 191 tokens under a 192-token budget. The original traces support testing a separate approach budget, with some risk of clipping approach reasoning.

## Request reliability and time

| Policy | Requests | High % | Routine near cap | Mean routine tokens | Cache | Cache on cap changes | TTFT s | Reason tokens | Decode tok/s | Parse | Length stops | Joint | No-op | Error time s/ep | No-op time s/ep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_C | 90 | 17.8% | 44/74 | 161.16 | 87.9% | 87.9% | 0.399 | 189.28 | 80.13 | 0 | 0 | 15 | 42.2% | 54.20 | 60.47 |
| W4_A | 78 | 61.5% | 21/30 | 165.80 | 86.4% | 86.3% | 0.368 | 252.26 | 79.86 | 0 | 0 | 22 | 3.8% | 85.90 | 7.08 |
| W4_B | 67 | 70.1% | 15/20 | 186.60 | 87.1% | 87.6% | 0.435 | 277.42 | 79.92 | 0 | 0 | 1 | 0.0% | 4.42 | 0.00 |
| W4_C | 65 | 83.1% | 10/11 | 124.64 | 83.6% | 73.1% | 0.370 | 279.45 | 81.32 | 0 | 0 | 1 | 0.0% | 2.65 | 0.00 |

The audit reconstructed all 210 new requests from the saved observations and actions, verified image and archive hashes, checked exact rendered prefixes, and reconciled server token counts, budgets and execution logs. 210/210 assistant replies matched the action grammar. The last two time columns count entire affected turns and can overlap.

W4_C changed budgets only six times, all on turns 2, 5 or 6. These short histories had 73.1% cache reuse. From turn 16 onward W4_C reused 89.6% of prompt tokens. All six changes preserved the rendered prefix. The early-turn timing of changes matters when interpreting this comparison.

For the six same-resolution W4_A and W4_C first turns, the text, sampling options and observable signals matched W3_C. 0/18 resized JPEGs matched byte for byte. Mean absolute RGB difference was 0.7722/255. 1/6 opening action lines matched. Matching seeds therefore controls only part of the variation. A also removed the Wave 3 cooldown. B and C change multiple factors, and each group has just three seeds.

## Non-scored simulator profile from W3_C

The 90 archived turns agree with the raw step logs on all three seeds. These are per-turn means across the original three runs. The rows above the total are disjoint. No extra simulator run was required.

| Counter | Measured interval | Seconds/turn | Share of non-inference |
| --- | --- | --- | --- |
| physics_step_s | Physics-only world steps | 1.364718 | 37.3% |
| render_step_s | World steps with both physics and rendering | 1.490695 | 40.8% |
| observe_render_s | Observation renders including warm-up | 0.283717 | 7.8% |
| resize_s | Read, convert, resize and re-encode three views | 0.057940 | 1.6% |
| base64_s | Base64 and construction of image parts | 0.000168 | 0.0% |
| capture_other_incl_source_jpeg_s | Remaining capture, including source JPEG and observation I/O | 0.242458 | 6.6% |
| control_other_s | Action execution outside world steps | 0.194081 | 5.3% |
| host_other_s | Remaining Python and host work | 0.022257 | 0.6% |
| sim_wall_s | Total within-step non-inference time | 3.656033 | 100.0% |

The raw JPEG timer averaged **0.015638 s**. It times image saves in both observation capture and resizing. Adding it to the table would count overlapping work twice. The capture, control and host remainder including source JPEG was 0.458796 s. These timers cannot separate source-only JPEG time or pure Python execution. Between-turn bookkeeping added 0.000707 s/turn to episode wall time.

World calls took **3.139129 s/turn (85.9%)**. The rendering step includes physics, so these logs cannot measure a pure rendering speedup. All work outside world calls combined was 0.516903 s/turn. Even eliminating that entire amount saves only 9.82 s over 19 W3_C-average turns. Resize and base64 alone account for 1.10 s at that horizon.

### Why a 19-turn success took more simulator time than the 22-turn replay

| Run | Turns | Control ticks | Ticks/turn | World step ms/tick | World steps s | Observation renders s | Other s | Non-inference s/turn |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2 warm-up replay | 22 | 4086 | 185.73 | 13.61 | 55.62 | 5.56 | 8.61 | 3.17 |
| W3_C pooled | 90 | 19212 | 213.47 | 13.38 | 256.99 | 25.53 | 46.52 | 3.66 |
| W4_A pooled | 78 | 22632 | 290.15 | 12.98 | 293.71 | 21.06 | 50.27 | 4.68 |
| W4_B pooled | 67 | 17050 | 254.48 | 14.09 | 240.25 | 19.79 | 38.03 | 4.45 |
| W4_C 2042 | 19 | 4504 | 237.05 | 15.57 | 70.15 | 4.93 | 12.69 | 4.62 |
| W4_C pooled | 65 | 16210 | 249.38 | 12.55 | 203.36 | 17.96 | 37.37 | 3.98 |

The saved two-frame replay took 69.79 s. W4_C seed 2042 took 87.77 s outside inference within turns. At the replay rate, 418 additional control ticks account for 5.69 s of the difference. The higher measured time per tick accounts for another 8.84 s. The remaining 3.45 s is observation and other work. This accounting uses measured wall time per controller tick, including both kinds of world steps. It does not isolate GPU contention because the motion sequences differ. Pooled rows sum three runs.

## Matched-seed Pareto comparison

All 15 policies use seeds 42, 1042 and 2042. Success, lift, placement and error columns are totals. Turns and times are episode means unless labeled otherwise. TTFT and reasoning average over individual requests. Cache is summed cached tokens divided by summed prompt tokens including cold turns. The baseline has no cache counters. No-op rate pools stationary repeats across turns.

| Policy | Success /3 | Lift /3 | Place /3 | Mean held gap cm | Turns | No-op | Parse | Joint | Cache | TTFT s | Reason tokens | Infer s | Sim s | Mean s | Best s | Worst s | ≤120 /3 | Success ≤120 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32_continuous | 1 | 2 | 1 | 10.66 | 50.67 | 40.1% | 0 | 46 | — | 3.580 | 810.63 | 766.96 | 500.44 | 1267.39 | 398.44 | 1884.40 | 0 | 0 |
| C1_mem_recent1_xhigh | 0 | 3 | 0 | 29.47 | 40 | 27.5% | 12 | 30 | 0.0% | 0.960 | 2000.33 | 1091.16 | 281.51 | 1372.67 | 1333.91 | 1417.86 | 0 | 0 |
| C2_mem_recent1_nothink | 0 | 0 | 0 | — | 40 | 18.3% | 1 | 50 | 0.0% | 0.936 | 0.00 | 62.54 | 303.97 | 366.51 | 331.06 | 389.11 | 0 | 0 |
| C3_mem_recent1_low256 | 0 | 0 | 0 | — | 35 | 6.7% | 13 | 44 | 0.0% | 0.919 | 248.71 | 168.74 | 264.09 | 432.83 | 273.67 | 517.73 | 0 | 0 |
| C4_adaptive_v1 | 0 | 0 | 0 | — | 40 | 7.5% | 19 | 37 | 0.0% | 0.931 | 317.46 | 229.74 | 252.71 | 482.45 | 448.14 | 500.33 | 0 | 0 |
| W2_A_lowres640_multiturn_low | 0 | 2 | 0 | 23.83 | 35 | 39.0% | 0 | 1 | 90.7% | 0.513 | 315.12 | 180.50 | 112.42 | 292.92 | 256.51 | 325.95 | 0 | 0 |
| W2_B_anchor_text_multiturn_low | 0 | 0 | 0 | — | 35 | 78.1% | 0 | 3 | 64.6% | 0.326 | 207.55 | 124.96 | 93.49 | 218.45 | 179.04 | 274.90 | 0 | 0 |
| W2_C_lowres640_adaptive_edge | 0 | 0 | 0 | — | 35 | 43.8% | 0 | 11 | 86.5% | 0.596 | 146.78 | 106.52 | 106.62 | 213.14 | 180.88 | 229.35 | 0 | 0 |
| W2_D_lowres640_adaptive_turbo | 0 | 0 | 0 | — | 35 | 14.3% | 0 | 28 | 86.4% | 0.604 | 46.90 | 63.61 | 137.69 | 201.30 | 178.81 | 230.81 | 0 | 0 |
| W3_A_low512_holdfix | 0 | 1 | 0 | 14.79 | 30 | 12.2% | 0 | 24 | 89.7% | 0.476 | 351.44 | 164.56 | 160.48 | 325.04 | 262.76 | 368.87 | 0 | 0 |
| W3_B_prefixsafe_med_adaptive | 0 | 1 | 0 | 19.70 | 22 | 9.1% | 0 | 7 | 89.0% | 0.458 | 227.47 | 85.74 | 108.10 | 193.84 | 46.79 | 316.95 | 1 | 0 |
| W3_C_res512_prefixsafe_adaptive | 0 | 2 | 0 | 22.29 | 30 | 42.2% | 0 | 15 | 87.9% | 0.399 | 189.28 | 101.54 | 109.70 | 211.24 | 174.67 | 271.14 | 0 | 0 |
| W4_A_carry_aware_512 | 0 | 2 | 0 | 22.99 | 26 | 3.8% | 0 | 22 | 86.4% | 0.368 | 252.26 | 107.91 | 121.70 | 229.61 | 198.45 | 258.22 | 0 | 0 |
| W4_B_carry640_res640_recover | 1 | 3 | 1 | 9.49 | 22.33 | 0.0% | 0 | 1 | 87.1% | 0.435 | 277.42 | 101.11 | 99.37 | 200.49 | 148.79 | 260.97 | 0 | 0 |
| W4_C_carry512_turbo128_approach | 2 | 3 | 2 | 14.17 | 21.67 | 0.0% | 0 | 1 | 83.6% | 0.370 | 279.45 | 95.74 | 86.24 | 181.98 | 138.94 | 241.20 | 0 | 0 |

The baseline and Waves 1–4 allowed 65, 40, 35, 30 and 28 turns respectively. Waves 2–4 used paused rendering. These changes affect cross-wave timing. The 120 s count includes early unsuccessful exits. The last column counts only successful episodes within that threshold.

| Time criterion | Non-dominated policies |
| --- | --- |
| Mean wall | W4_C |
| Worst observed wall | W2_C, W4_C |

A policy is on a frontier if no other policy has at least as many successes and no greater latency with one strict improvement. A fast failure can appear on a frontier. Worst time is the maximum over three trials, with no guarantee for unseen seeds.

## Next experiments

1. **Verify the first lateral move from the images.** On W4_C seed 42 the model repeated a direction that widened the gap. Ask for one short probe when the wrist view is occluded, then compare the previous and current external views for visible progress toward the plate. Recheck the TCP axes if the banana moved away. After agreement across views, test fewer longer moves. The fastest successful run used 18 turns at 7.72 s/turn. At that mean cost, 15 turns fit in 120 s. On W4_C seed 2042, turns 9–17 each requested 4 cm. Use the existing 5–6 cm range only for visibly aligned, unobstructed transit in a separate ablation. Retain fine positioning near the rim. Check execution time and joint errors as well as the turn count.

2. **Test recovery separately from release.** A seed 1042 accumulated 15 failed actions costing 152.19 s. After repeated downward failures, ask for a small clearance move before another descent. Separately test a two-view visual check of both ends of the banana before opening. B seed 1042 demonstrates why a trouble-free carry can still miss containment. Keep physical scores and goal gaps offline.

3. **Measure decode and simulator savings independently.** Replay fixed prompts to test faster decode with the same action grammar. Benchmark CPU affinity and asynchronous archival of immutable frames on a non-scored replay. Check timing against both solo and two-worker runs, and check telemetry, depth and model JPEG hashes before adopting a change. Keep the physics steps and camera warm-up fixed.

Validate any gain on additional seeds after the matched comparison. Report completed placements within the cutoff separately from episodes that merely exit early.

## Experiment

Nine closed-loop trials used `replace_wrist` with `front32`, seeds 42, 1042 and 2042, and a 28-turn limit. Isaac ran on GPUs 0 and 2 with paused transit rendering and two extra warm-up renders before observation. GPU 6 served the existing Qwen3.8-27B-NVFP4-RTX5090 instance. The first user turn retained the official prompt. Each later turn appended the observable status and three LANCZOS Q90 JPEGs to the native user/assistant history. Every request used the Wave 2 action grammar, enabled thinking, constant medium effort and a 256-token action reserve.

| Policy | Pixels per view | Visual tokens/turn | High | Routine | Cues |
| --- | --- | --- | --- | --- | --- |
| W4_A_carry_aware_512 | 512×384 | 576 | 512 | 192 | Wave 3 hold and repeat |
| W4_B_carry640_res640_recover | 640×480 | 900 | 640 | 192 | Hold, clearance, repeat and recovery |
| W4_C_carry512_turbo128_approach | 512×384 | 576 | 512 | 128 | Hold, clearance, repeat and recovery |

The high budget applied on turn 1, entry from above 4 cm to at most 4 cm (rearmed above 6 cm), measured opening changes of at least 0.08, each immediately preceding execution failure, the last two stationary commands with equal gripper requests, and **every** holding candidate. A candidate required a previous request ≤0.10 and measured opening strictly between 0.05 and 0.85. No cooldown suppressed those events. The near-grasp test used the smaller available TCP-Z ray distance.

A and B used 192 elsewhere. B used 640 for every high event. C used 128 only on otherwise routine turns with measured opening ≥0.85 and known TCP-Z >5 cm. It used 512 for the remaining cases, including missing depth. B and C added clearance advice only for a holding candidate and recovery advice only after a failed command. No action was overridden. Poses, contact forces, plate containment and gap calculations were used only for offline analysis and scoring.

The unchanged 1.1.3 scorer requires a sample with more than 1 cm of lift and more than 0.1 N at each finger. Placement independently requires final mesh containment, supported height, release and speed below 0.02 m/s. Success requires both. Model declarations stop the loop without granting credit.

## Verification and files

At 2026-12-16T06:55:27+00:00 the original GPU 6 server returned HTTP 200 and advertised the expected model and 49,152-token window. See [server settings](server.json). The server stayed running.

The [Wave 4 summary](wave4_summary.csv) contains three group rows and nine trial rows. The [master comparison](wave4/master_pareto.csv) includes per-seed columns and both Pareto flags. The [45 trial rows](wave4/all_trials.csv) and [physical checks](wave4/physical_checks.csv) give the full history. Blank fields indicate unavailable or inapplicable values.

The [request log](wave4/requests.csv), action diagnostics (`wave4/action_diagnostics.csv`), carry counts (`wave4/carry_diagnostics.csv`), first frames (`wave4/first_turn_checks.csv`), [simulator profile](wave4/w3c_sim_profile.csv), world step costs (`wave4/world_costs.csv`) and [protocol with source hashes](wave4/protocol.json) support the calculations. Rebuild with `./python.sh experiments/banana_speed/w4_report.py` from the repository root with the same server running.


> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
