# Banana 1.1.3 · Wave 3

**0/3 policies achieved at least one success and a worst observed wall time of 120 s or less.** The nine trials had 0 successes, 4 qualifying lifts and 0 terminal placements.

W3_C had the shortest observed worst case at 271.1 s and recorded 2/3 qualifying lifts. W3_B had the fastest mean at 193.8 s. The 120 s threshold was met by 1/9 runs, including 1 incorrect completion declaration. No qualifying placement occurred within the time limit. Across all 12 conditions, front32 remains the only one with a successful placement.

All 246 requests were checked against saved images, actions, controller status and raw token usage. 246 matched the grammar, 0 failed parsing and 0 ended at the output limit.

**First lifts occurred by 59.94 s in all 4 qualifying runs.** The earliest was W3_C seed 42 on turn 6, ending at 42.8 s. Peak height while grasped was 8.69 cm above the initial position. Across those trials, the closest the banana came to the plate center while grasped was 14.79 cm. The shortest time spent on the remaining turns was 127.96 s.

## Cross-wave Pareto comparison

Each condition uses seeds 42, 1042 and 2042. Outcome and error columns are totals. Turns and times are per-episode means unless labeled otherwise. TTFT and reasoning average over requests. Prefix hit is total cached tokens divided by total prompt tokens, including cold turns. No-op rate pools turns. All times are seconds.

| Condition | Success /3 | Lift /3 | Place /3 | Turns | No-op | Parse | Joint | Prefix hit | TTFT/turn | Reasoning/turn | Inference | Sim | Mean wall | Best | Worst | ≤120 /3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32_continuous | 1 | 2 | 1 | 50.67 | 40.1% | 0 | 46 | — | 3.580 | 810.63 | 766.96 | 500.44 | 1267.39 | 398.44 | 1884.40 | 0 |
| C1_mem_recent1_xhigh | 0 | 3 | 0 | 40 | 27.5% | 12 | 30 | 0.0% | 0.960 | 2000.33 | 1091.16 | 281.51 | 1372.67 | 1333.91 | 1417.86 | 0 |
| C2_mem_recent1_nothink | 0 | 0 | 0 | 40 | 18.3% | 1 | 50 | 0.0% | 0.936 | 0.00 | 62.54 | 303.97 | 366.51 | 331.06 | 389.11 | 0 |
| C3_mem_recent1_low256 | 0 | 0 | 0 | 35 | 6.7% | 13 | 44 | 0.0% | 0.919 | 248.71 | 168.74 | 264.09 | 432.83 | 273.67 | 517.73 | 0 |
| C4_adaptive_v1 | 0 | 0 | 0 | 40 | 7.5% | 19 | 37 | 0.0% | 0.931 | 317.46 | 229.74 | 252.71 | 482.45 | 448.14 | 500.33 | 0 |
| W2_A_lowres640_multiturn_low | 0 | 2 | 0 | 35 | 39.0% | 0 | 1 | 90.7% | 0.513 | 315.12 | 180.50 | 112.42 | 292.92 | 256.51 | 325.95 | 0 |
| W2_B_anchor_text_multiturn_low | 0 | 0 | 0 | 35 | 78.1% | 0 | 3 | 64.6% | 0.326 | 207.55 | 124.96 | 93.49 | 218.45 | 179.04 | 274.90 | 0 |
| W2_C_lowres640_adaptive_edge | 0 | 0 | 0 | 35 | 43.8% | 0 | 11 | 86.5% | 0.596 | 146.78 | 106.52 | 106.62 | 213.14 | 180.88 | 229.35 | 0 |
| W2_D_lowres640_adaptive_turbo | 0 | 0 | 0 | 35 | 14.3% | 0 | 28 | 86.4% | 0.604 | 46.90 | 63.61 | 137.69 | 201.30 | 178.81 | 230.81 | 0 |
| W3_A_low512_holdfix | 0 | 1 | 0 | 30 | 12.2% | 0 | 24 | 89.7% | 0.476 | 351.44 | 164.56 | 160.48 | 325.04 | 262.76 | 368.87 | 0 |
| W3_B_prefixsafe_med_adaptive | 0 | 1 | 0 | 22 | 9.1% | 0 | 7 | 89.0% | 0.458 | 227.47 | 85.74 | 108.10 | 193.84 | 46.79 | 316.95 | 1 |
| W3_C_res512_prefixsafe_adaptive | 0 | 2 | 0 | 30 | 42.2% | 0 | 15 | 87.9% | 0.399 | 189.28 | 101.54 | 109.70 | 211.24 | 174.67 | 271.14 | 0 |

The time threshold counts every episode, including early false declarations. The master CSV also gives the number of successes within 120 s. The baseline has no request cache counters. The turn limits were 65 for front32, 40 in Wave 1, 35 in Wave 2 and 30 in Wave 3. The two later waves paused rendering during transit. These differences affect timing comparisons.

A condition is on a frontier when no other condition has at least as many successes and no greater latency, with one strict improvement. A zero-success point can be on a timing frontier. It does not satisfy the task.

| Latency objective | Non-dominated conditions |
| --- | --- |
| Mean wall | front32, W3_B |
| Worst observed wall | front32, W2_C |

## Wave 3 episodes

| Group | Seed | GPU | Success | Lift | Place | Turns | No-op | Parse | Joint | IK | Cache | Inference | Sim | Wall | Launch to score | Termination |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_A | 42 | 0 | 0 | 0 | 0 | 30 | 23.3% | 0 | 5 | 0 | 89.6% | 144.41 | 118.35 | 262.76 | 305.29 | step_limit |
| W3_A | 1042 | 0 | 0 | 1 | 0 | 30 | 10.0% | 0 | 13 | 0 | 89.9% | 177.78 | 191.09 | 368.87 | 408.75 | step_limit |
| W3_A | 2042 | 0 | 0 | 0 | 0 | 30 | 3.3% | 0 | 6 | 0 | 89.6% | 171.49 | 172.02 | 343.51 | 383.72 | step_limit |
| W3_B | 42 | 0 | 0 | 0 | 0 | 30 | 3.3% | 0 | 4 | 0 | 89.3% | 112.07 | 105.71 | 217.79 | 257.19 | step_limit |
| W3_B | 1042 | 2 | 0 | 0 | 0 | 6 | 0.0% | 0 | 1 | 0 | 65.1% | 24.82 | 21.97 | 46.79 | 89.03 | model_declared_done |
| W3_B | 2042 | 2 | 0 | 1 | 0 | 30 | 16.7% | 0 | 2 | 0 | 90.1% | 120.33 | 196.61 | 316.95 | 357.42 | step_limit |
| W3_C | 42 | 2 | 0 | 1 | 0 | 30 | 6.7% | 0 | 12 | 0 | 88.1% | 111.29 | 159.85 | 271.14 | 311.42 | step_limit |
| W3_C | 1042 | 2 | 0 | 0 | 0 | 30 | 76.7% | 0 | 3 | 0 | 87.8% | 91.20 | 83.46 | 174.67 | 214.71 | step_limit |
| W3_C | 2042 | 2 | 0 | 1 | 0 | 30 | 43.3% | 0 | 0 | 0 | 87.9% | 102.12 | 85.80 | 187.92 | 227.82 | step_limit |

Wall is measured from the first observation through loop exit. Sim includes all non-inference work such as image preparation, physics, control and rendering. Launch to score includes Isaac startup, the terminal observation and scoring. vLLM stayed warm. A declaration immediately ends the episode and never grants a success on its own.

| Group | Seed | Bilateral samples | Lift samples | First lift turn | Through lift s | Peak held cm | Closest held gap cm | Inside | Supported | Released | Quiet |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_A | 42 | 4 | 0 | — | — | — | — | 0 | 1 | 0 | 0 |
| W3_A | 1042 | 633 | 159 | 6 | 52.17 | 3.54 | 14.79 | 0 | 0 | 1 | 1 |
| W3_A | 2042 | 0 | 0 | — | — | — | — | 0 | 1 | 0 | 0 |
| W3_B | 42 | 0 | 0 | — | — | — | — | 0 | 1 | 0 | 1 |
| W3_B | 1042 | 0 | 0 | — | — | — | — | 1 | 1 | 0 | 1 |
| W3_B | 2042 | 470 | 254 | 7 | 51.55 | 3.96 | 19.70 | 0 | 1 | 0 | 0 |
| W3_C | 42 | 336 | 226 | 6 | 42.82 | 8.69 | 24.99 | 0 | 1 | 1 | 1 |
| W3_C | 1042 | 0 | 0 | — | — | — | — | 0 | 1 | 1 | 1 |
| W3_C | 2042 | 439 | 272 | 9 | 59.94 | 7.36 | 19.60 | 0 | 1 | 1 | 0 |

The original 1.1.3 terminal scorer requires a sampled lift over 1 cm with both finger forces above 0.1 N, plus a terminal object inside the target at supported height, released and moving below 0.02 m/s. The held gap is the smallest horizontal center distance to the plate on qualifying samples. Time through lift sums measured step durations through the end of the first qualifying turn. These checks use saved telemetry offline only.

## From lift to placement

| Group | Seed | Lift turn | Time through lift | Turns after | Time after | No-ops after | Errors after | Error s after | Closest held gap cm | Place |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 1042 | 19 | 148.60 | 16 | 177.32 | 3 | 0 | 0 | 18.79 | 0 |
| W2_A | 2042 | 14 | 98.37 | 21 | 158.11 | 12 | 0 | 0 | 28.86 | 0 |
| W3_A | 1042 | 6 | 52.17 | 24 | 316.68 | 3 | 13 | 207.67 | 14.79 | 0 |
| W3_B | 2042 | 7 | 51.55 | 23 | 265.38 | 4 | 1 | 19.59 | 19.70 | 0 |
| W3_C | 42 | 6 | 42.82 | 24 | 228.30 | 2 | 12 | 130.10 | 24.99 | 0 |
| W3_C | 2042 | 9 | 59.94 | 21 | 127.96 | 11 | 0 | 0 | 19.60 | 0 |

Only episodes with qualifying lifts are shown. The two times sum step measurements, so they exclude small intervals of host bookkeeping between turns. All remaining turns count, even if the banana was dropped or the robot tried again.

On B seed 2042, the 18 turns with exactly 258 controller ticks took 3.17–11.60 s each outside inference. Tick count alone was insufficient to predict simulation cost. The run had no change in controller or physics settings.

## What followed each cue

| Group | Turns | No-ops | Rate | No-op s/ep | Hold eligible | Moves then | Command 0 | Echo then | All echoes | Warn eligible | No-op again | Executed change | Error | Declared done |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 90 | 39 | 43.3% | 73.58 | 51 | 14 | 11 | 3 | 5 | 39 | 29 | 9 | 1 | 0 |
| W3_A | 90 | 11 | 12.2% | 21.23 | 30 | 28 | 28 | 0 | 0 | 11 | 6 | 1 | 4 | 0 |
| W3_B | 66 | 6 | 9.1% | 12.79 | 23 | 16 | 16 | 0 | 0 | 6 | 1 | 5 | 0 | 0 |
| W3_C | 90 | 38 | 42.2% | 60.47 | 28 | 22 | 22 | 0 | 0 | 36 | 30 | 3 | 3 | 0 |

To compare the same maximum horizon, this table truncates Wave 2 A at turn 30 and evaluates the cue predicates retrospectively. Wave 2 did not send these notes. Its full 35-turn metrics and terminal outcomes remain in the master comparison. Wave 3 counts only turns actually taken.

A no-op is a nonterminal request with zero translation, zero rotation and the previous requested opening. An echo is an arm move requesting exactly the measured partial opening, strictly between 0 and 1. Command 0 and Echo then count only moves after a hold cue. An executed change after a warning is a nonterminal motion or opening change with physics ticks and no reported error. Progress toward the plate still needs separate verification.

The hold note appeared 81 times. The last recorded sample before those decisions showed bilateral contact 55 times. That sample may precede capture by up to seven controller ticks. Partial opening is an imperfect grasp indicator. No force or object data entered a prompt or decision.

Turn 1 was checked for A against Wave 2 A and for B against Wave 2 C on each seed. The initial prompt, supplied sensor values and request settings matched in all 6 pairs. Of the 18 image pairs, 0 were byte-identical. Mean decoded RGB difference was 0.609/255. The first action matched on 0/6 pairs. Variability can begin before the first cue. The comparison cannot isolate a causal effect from three matched seeds.

## Budget and cache audit

| Group | Calls | High tier | Natural stops | Length stops | Peak prompt | Prompt tokens | Cached tokens | Hit | Uncached/turn | TTFT sum/ep | Decode/ep | Decode tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_A | 90 | — | 77.8% | 0 | 33,019 | 1,578,379 | 1,416,000 | 89.7% | 1804.21 | 14.29 | 150.22 | 80.12 |
| W3_B | 66 | 18.2% | 42.4% | 0 | 33,207 | 1,078,404 | 960,000 | 89.0% | 1794.00 | 10.07 | 75.63 | 80.67 |
| W3_C | 90 | 17.8% | 46.7% | 0 | 23,343 | 1,131,747 | 995,200 | 87.9% | 1517.19 | 11.98 | 89.52 | 80.13 |

| Group | Tier | Effort | Cap | Calls | Reasoning/turn | Natural stops | Inference/turn | Errors | No-ops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_A | fixed | low | 512 | 90 | 351.44 | 77.8% | 5.49 | 24 | 11 |
| W3_B | high | medium | 512 | 12 | 359.92 | 75.0% | 5.65 | 2 | 1 |
| W3_B | routine | medium | 224 | 54 | 198.04 | 35.2% | 3.51 | 5 | 5 |
| W3_C | high | medium | 512 | 16 | 319.31 | 75.0% | 4.99 | 5 | 4 |
| W3_C | routine | medium | 192 | 74 | 161.16 | 40.5% | 3.04 | 10 | 34 |

A natural stop here means a normal stop with fewer than cap−1 reasoning tokens. The final slot can close thinking, so this is a conservative estimate. A cap-bound reply can still finish the action normally. Inference includes TTFT, decode and the short stream tail.

| Group | Tier vs previous | Calls | Prefix hit | Uncached/turn | TTFT/turn |
| --- | --- | --- | --- | --- | --- |
| W2_C | same | 73 | 91.7% | 1787.78 | 0.517 |
| W2_C | changed | 29 | 71.8% | 4992.14 | 0.821 |
| W2_D | same | 75 | 91.6% | 1789.51 | 0.521 |
| W2_D | changed | 27 | 70.1% | 5270.85 | 0.868 |
| W3_B | same | 42 | 90.7% | 1745.81 | 0.485 |
| W3_B | changed | 21 | 86.4% | 1813.38 | 0.422 |
| W3_C | same | 59 | 88.6% | 1553.14 | 0.416 |
| W3_C | changed | 28 | 87.9% | 1388.75 | 0.378 |

This split excludes turn 1. Wave 2 C and D changed effort when switching tiers. Wave 3 B and C changed only the cap, with constant medium effort. Every new request retained all prior user and assistant messages. The audit rebuilt each rendered prompt and checked the preceding user history as an exact prefix. vLLM caches in 1,600-token blocks. New images, block boundaries and short episodes keep the overall ratio below 100%. Percentages on switch turns also depend on when switches happened.

## Time spent on motion and stalls

| Group | Inference/turn | Sim/turn | Wall/turn | Physics + render/turn | Image ms/turn | No-op s/ep | Error s/ep | Longest no-op run | False done | Success ≤120 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W3_A | 5.49 | 5.35 | 10.83 | 4.79 | 72.34 | 21.23 | 122.26 | 7 | 0 | 0 |
| W3_B | 3.90 | 4.91 | 8.81 | 4.35 | 73.46 | 12.79 | 25.13 | 2 | 1 | 0 |
| W3_C | 3.38 | 3.66 | 7.04 | 3.14 | 73.75 | 60.47 | 54.20 | 12 | 0 | 0 |

Physics plus render covers world stepping with and without rendering and observation-only renders. Image time covers source JPEG saving, LANCZOS resizing, JPEG Q90 encoding and base64. Both are included in Sim. The no-op and error columns include inference for those turns and can overlap.

A 30-turn episode allows 4.00 s per turn for the 120 s target. Non-inference time alone exceeded 120 s in 4/9 runs. Launch and terminal work added 40.6 s on average. The lowest-latency trial used 6 turns.

## Interpretation

| Group | First 30 turns × 3 | No-ops | No-op s/ep | Execution errors | Error s/ep | Inference s/ep | Sim s/ep | Step sum s/ep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 90 | 39 | 73.58 | 1 | 5.75 | 151.34 | 96.97 | 248.31 |
| W3_A | 90 | 11 | 21.23 | 24 | 122.26 | 164.56 | 160.46 | 325.02 |

This matched comparison uses the first 30 turns of each A run. The time spent repeating stationary commands fell, but extra time on failed commands outweighed that saving. A controller failure may follow an apparently reasonable action, so the counts alone cannot establish why failures increased.

**Budget changes.** Across 49 Wave 3 cap changes, 49 reused a prefix. Mean uncached tokens per switch fell from 5,127 in Wave 2 C/D to 1,571 in Wave 3 B/C. These groups differ in image size, history length and timing of switches. The comparison is descriptive.

**Visual compression.** C used 576 image tokens per new turn, 36% fewer than B and 4.69× fewer than the original 2,700. Its mean TTFT was 0.399 s versus 0.458 s for B. The routine thinking cap also fell from 224 to 192. The two effects cannot be separated from this comparison.

**Holding and stalling.** At the 30-turn horizon, Wave 2 A had 5 moving partial-opening matches and 39 no-ops in 90 turns. Wave 3 A had 0 matches and 11 no-ops in 90 turns. Across Wave 3, 66/66 motion commands after a hold cue requested 0.00. Of 53 warnings, 37 were followed by another no-op and 9 by a successfully executed change.

**Elapsed time.** 55 repeated stationary commands consumed 283.5 s and 46 failed commands consumed 604.8 s across the nine runs. The costs include physical motion and settling. Skipping those steps would change the trajectory. Wave 2’s successful 22-action replay took 69.79 s with the same two warm-up renders. That reference movement sequence leaves 50.21 s, or 2.28 s per decision, for inference and overhead at the 120 s target.

**Early declaration.** B seed 1042 ended on turn 6 in 46.79 s. The object was inside the target at supported height and quiet, but it was unreleased. There were no bilateral contact samples and no qualifying lift. This episode lowers the mean without demonstrating successful manipulation.

## Next test

Start with W3_C for its measured worst-case timing. Retain the fixed effort and compare a single new recovery instruction against the current cues. On a new execution error, ask the model to check the last direction against the current views and choose a smaller correction. On a carry turn, test an explicit visual check of the plate before release. Evaluate these changes separately, tracking time to first qualifying lift, subsequent errors, terminal placement and success within 120 s. Continue to score the physical state after any completion declaration.

## Protocol and reproducibility

Nine fresh Isaac episodes used task 1.1.3, replace_wrist, front32, a 30-turn cap and the same two warm-up renders as Wave 2. The workers used GPU 0 or 2, with the viewport and camera updates paused only during transit. The controller, physics, terminal checks and camera order were unchanged. The first sampling seed was 42, 1042 or 2042, then increased by one per turn. All messages kept their original roles, all prior images remained and each assistant turn contained only its action.

A used 640×480 and low-512. B used 640×480 and medium-512/224. C used 512×384 and medium-512/192. Each observation cost 900 visual tokens in A and B and 576 in C. Every request had thinking enabled, 256 additional output tokens and the Wave 2 regex, including its ±60° rotation bound. Images used LANCZOS and JPEG Q90. Sampling used temperature 1, top-p 0.95 and top-k 20.

Turn 1 used the official observation prompt unchanged. Later user messages used the Wave 2 observation text with only the two requested conditional notes. The hold note used the previous requested opening ≤0.10 and measured opening strictly between 0.05 and 0.85. The warning used a stationary command matching the preceding requested opening. No force, pose, goal distance or scoring information was sent to the model.

B and C reused Wave 2’s one-shot triggers. Turn 1, a crossing from above 4 cm to ≤4 cm on the minimum available signed depth with rearming above 6 cm, an opening change of at least 0.08, a new error or the first pair of stationary commands with identical opening selected 512. The next two turns consumed any events at the routine cap. The trigger had no effect on the two notes.

The original GPU 6 vLLM server was reused throughout. 49,152-token context, 120 images, FP8 KV, flashinfer_cutlass, prefix caching, Qwen3 reasoning parser. Health was HTTP 200 at 2026-12-16T04:38:46+00:00. See `server.json` for the UDS path.

The trial and aggregate CSV is `wave3_summary.csv`. The `wave3/` directory contains `master_pareto.csv`, `all_trials.csv`, `requests.csv`, `physical_checks.csv`, `cue_responses.csv`, `first_turn_pairs.csv`, `precheck.json`, source hashes in `protocol.json` and the raw runs. The historical launch time in the all-trials file is estimated from launch metadata and the result file timestamp. The historical cache field is blank where unrecorded.

From the repository root, run `./python.sh experiments/banana_speed/w3_audit.py` for a read-only audit. Use `./python.sh experiments/banana_speed/w3_report.py` to regenerate the files and refresh the health check with the server live.
