# Banana 1.1.3 · Wave 2

**0/4 conditions achieved a successful placement and a worst observed wall time ≤120 s.** No condition achieved a successful placement. The closest on timing alone was W2_C at 229.3 s. Across the matrix there were 0/12 successes, 2/12 qualifying lifts and 0/12 placements.

All 12 trials reached the 35-turn limit. The fastest episode took 178.8 s. W2_D had the lowest mean at 201.3 s, with a worst case of 230.8 s. D used under 30 s of inference on 0/3 seeds. The 1.5 s difference in C and D worst cases is too small to favor either policy on three seeds.

**Use A as the Wave 3 manipulation reference and D for routine-call timing.** A produced both qualifying lifts. Neither carry reached the plate. Keep front32 as the only placement-positive control.

**Memory.** A reused 90.7% of prompt tokens. B reused 64.6% with at most six images. B reduced mean TTFT from 0.513 to 0.326 s. Its no-op rate was 78.1% against 39.0% for A.

**Adaptive thinking.** D used 42.9 s less inference per episode than C and spent 31.1 s more outside inference. D had 29 execution errors versus 11 for C. The turn cap and physical trajectories matter when comparing inference savings.

The successful front32 reference was seed 42. Its 22 turns took 398.44 s, including 163.71 s of non-inference work and 234.73 s of inference (33.14 s TTFT, 201.54 s decode and 0.05 s stream tail). It had 7 repeated stationary commands. A hold can be useful during a grasp, so removing every stationary action would change the physical trajectory.

## Comparison

Each row covers the same three seeds. Success, lift, place, parse errors and joint errors are totals. Turns and timing columns are episode means unless marked worst or per turn. No-op, TTFT and reasoning means pool all turns. Cache hit rate weights by submitted prompt tokens. Times are seconds.

| Condition | Success /3 | Lift /3 | Place /3 | Turns | No-op | Parse | Joint | Prefix hit | TTFT/turn | Reasoning/turn |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32_continuous | 1 | 2 | 1 | 50.67 | 40.1% | 0 | 46 | — | 3.580 | 810.63 |
| C2_mem_recent1_nothink | 0 | 0 | 0 | 40 | 18.3% | 1 | 50 | 0.0% | 0.936 | 0.00 |
| C1_mem_recent1_xhigh | 0 | 3 | 0 | 40 | 27.5% | 12 | 30 | 0.0% | 0.960 | 2000.33 |
| W2_A_lowres640_multiturn_low | 0 | 2 | 0 | 35 | 39.0% | 0 | 1 | 90.7% | 0.513 | 315.12 |
| W2_B_anchor_text_multiturn_low | 0 | 0 | 0 | 35 | 78.1% | 0 | 3 | 64.6% | 0.326 | 207.55 |
| W2_C_lowres640_adaptive_edge | 0 | 0 | 0 | 35 | 43.8% | 0 | 11 | 86.5% | 0.596 | 146.78 |
| W2_D_lowres640_adaptive_turbo | 0 | 0 | 0 | 35 | 14.3% | 0 | 28 | 86.4% | 0.604 | 46.90 |

| Group | TTFT sum | Decode | Inference | Sim | Wall | Worst wall | Launch to score | ≤120 s /3 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32 | 181.37 | 585.42 | 766.96 | 500.44 | 1267.39 | 1884.40 | 1318.19 est. | 0 |
| W1 C2 | 37.44 | 24.98 | 62.54 | 303.97 | 366.51 | 389.11 | 407.56 | 0 |
| W1 C1 | 38.41 | 1052.67 | 1091.16 | 281.51 | 1372.67 | 1417.86 | 1412.98 | 0 |
| W2_A | 17.94 | 162.50 | 180.50 | 112.42 | 292.92 | 325.95 | 332.84 | 0 |
| W2_B | 11.39 | 113.51 | 124.96 | 93.49 | 218.45 | 274.90 | 258.25 | 0 |
| W2_C | 20.84 | 85.61 | 106.52 | 106.62 | 213.14 | 229.35 | 252.32 | 0 |
| W2_D | 21.13 | 42.39 | 63.61 | 137.69 | 201.30 | 230.81 | 240.86 | 0 |

Wave 1 had no placements. C2 was fastest and C1 had the most qualifying lifts, so both are shown. The historical baseline allowed 65 turns, Wave 1 allowed 40 and Wave 2 allowed 35. Changes in history, format constraint, rendering, server load and horizon prevent a single-factor causal interpretation. The baseline lacked request cache counters. Its launch-to-score value is estimated from the recorded launch time and trial-result file modification time.

Wall spans the first capture through the final loop evaluation. Sim is all non-inference wall time, including capture, encoding, control, physics, rendering, telemetry and host work. TTFT is measured from the client request to the first streamed token. Decode covers reasoning and action after the first chunk. Inference also includes the stream tail. Launch-to-score adds fresh Isaac startup, preparation, the terminal observation and scoring, with vLLM already warm.

## Wave 2 trials

| Group | Seed | GPU | Success | Lift | Place | Turns | No-op | Parse | Joint | IK | Cache | Inference | Sim | Wall | Launch to score | Termination |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 42 | 0 | 0 | 0 | 0 | 35 | 25.7% | 0 | 0 | 0 | 90.8% | 192.04 | 104.26 | 296.30 | 337.38 | step_limit |
| W2_A | 1042 | 0 | 0 | 1 | 0 | 35 | 34.3% | 0 | 1 | 0 | 90.7% | 185.31 | 140.65 | 325.95 | 364.67 | step_limit |
| W2_A | 2042 | 2 | 0 | 1 | 0 | 35 | 57.1% | 0 | 0 | 0 | 90.7% | 164.17 | 92.34 | 256.51 | 296.48 | step_limit |
| W2_B | 42 | 0 | 0 | 0 | 0 | 35 | 82.9% | 0 | 0 | 0 | 64.1% | 102.48 | 76.56 | 179.04 | 217.93 | step_limit |
| W2_B | 1042 | 2 | 0 | 0 | 0 | 35 | 85.7% | 0 | 0 | 0 | 65.2% | 125.88 | 75.53 | 201.41 | 242.71 | step_limit |
| W2_B | 2042 | 2 | 0 | 0 | 0 | 35 | 65.7% | 0 | 3 | 0 | 64.4% | 146.51 | 128.39 | 274.90 | 314.11 | step_limit |
| W2_C | 42 | 0 | 0 | 0 | 0 | 35 | 8.6% | 0 | 4 | 0 | 86.3% | 114.30 | 115.04 | 229.35 | 268.79 | step_limit |
| W2_C | 1042 | 0 | 0 | 0 | 0 | 35 | 40.0% | 0 | 7 | 0 | 87.0% | 101.34 | 127.84 | 229.18 | 268.22 | step_limit |
| W2_C | 2042 | 2 | 0 | 0 | 0 | 35 | 82.9% | 0 | 0 | 0 | 86.1% | 103.90 | 76.98 | 180.88 | 219.95 | step_limit |
| W2_D | 42 | 0 | 0 | 0 | 0 | 35 | 40.0% | 0 | 11 | 0 | 86.0% | 77.33 | 153.48 | 230.81 | 270.74 | step_limit |
| W2_D | 1042 | 2 | 0 | 0 | 0 | 35 | 2.9% | 0 | 7 | 0 | 86.2% | 58.83 | 135.46 | 194.29 | 233.62 | step_limit |
| W2_D | 2042 | 2 | 0 | 0 | 0 | 35 | 0.0% | 0 | 10 | 1 | 86.9% | 54.69 | 124.13 | 178.81 | 218.21 | step_limit |

A no-op is a nonterminal zero-translation, zero-rotation command that repeats the previous requested opening. A changed gripper request is excluded. Joint errors are controller joint-target failures. Parse and controller errors consume a turn. The CSV reports IK and all execution errors separately.

## Cache and thinking behavior

| Group | Turns | Peak prompt | Prompt total | Cached total | Prefix hit | Uncached/turn | High tier | Natural stop | Length stops |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 105 | 37,436 | 2,085,786 | 1,892,800 | 90.7% | 1837.96 | — | 70.5% | 0 |
| W2_B | 105 | 7,446 | 557,602 | 360,000 | 64.6% | 1881.92 | — | 89.5% | 0 |
| W2_C | 105 | 37,394 | 2,083,879 | 1,801,600 | 86.5% | 2688.37 | 15.2% | 28.6% | 0 |
| W2_D | 105 | 37,419 | 2,085,215 | 1,801,600 | 86.4% | 2701.10 | 14.3% | 53.3% | 0 |

The hit rate is the sum of vLLM cached_tokens divided by the sum of prompt_tokens, including cold requests. It excludes the separate vision encoder cache. The hybrid model uses 1,600-token cache blocks. Short prompts can have a lower percentage and still require fewer uncached tokens.

For B on turns 3 onward, 354,863 of 431,428 tokens through turn t−2 were covered by the returned prefix counts (82.3%). This attribution clips the measured contiguous cached prefix to the locally tokenized boundary. It is distinct from the all-prompt hit rate.

The committed user/assistant pairs stayed unchanged. The checkpoint template also puts low-effort instructions in the system header. Medium and thinking-off omit those instructions. An adaptive switch can therefore select a different rendered prefix even with an unchanged message history. The server can reuse blocks from a previous visit to that effort.

| Group | Effort vs previous | Requests | Prefix hit | Uncached/turn | TTFT/turn |
| --- | --- | --- | --- | --- | --- |
| W2_C | same | 73 | 91.7% | 1787.78 | 0.517 |
| W2_C | changed | 29 | 71.8% | 4992.14 | 0.821 |
| W2_D | same | 75 | 91.6% | 1789.51 | 0.521 |
| W2_D | changed | 27 | 70.1% | 5270.85 | 0.868 |

| Group | Tier | Requests | Effort | Cap | Mean reasoning | Natural stop | Inference/turn | No-ops | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_C | high | 16 | medium | 512 | 286.50 | 81.2% | 5.14 | 3 | 4 |
| W2_C | routine | 89 | low | 128 | 121.66 | 19.1% | 2.67 | 43 | 7 |
| W2_D | high | 15 | low | 384 | 328.33 | 53.3% | 5.87 | 1 | 7 |
| W2_D | routine | 90 | off | 0 | 0 | — | 1.14 | 14 | 22 |

Natural stop is a conservative estimate over thinking requests only. A normal stop with fewer than cap−1 reasoning tokens counts as natural. At cap−1 the next slot can be a forced closing token, so the request is classified as cap-bound. Thinking-off turns are excluded. An output length stop is separate.

| Group | First | Near entry | Opening change | New error | Stall entry | Cooldown suppressed | High calls |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W2_C | 3 | 4 | 16 | 4 | 4 | 10 | 16 |
| W2_D | 3 | 3 | 8 | 8 | 4 | 8 | 15 |

Events may overlap. A high decision suppresses the next two turns. During cooldown, edges are consumed without being queued. The trigger uses the minimum available signed depth, a crossing from above 4 cm to ≤4 cm and rearming only above 6 cm. Unknown depths do not establish crossings. A measured opening change of at least 0.08, the start of an execution-error run or the first pair of stationary commands with identical requested opening can also fire.

## Response to observable transitions

| Group | Event | Events | In cooldown | Two-turn windows | Arm motion in window |
| --- | --- | --- | --- | --- | --- |
| W2_C | gripper_change | 16 | 9 | 16 | 5 |
| W2_C | stall_entry | 4 | 1 | 4 | 1 |
| W2_C | error_entry | 4 | 2 | 4 | 0 |
| W2_D | gripper_change | 8 | 6 | 8 | 2 |
| W2_D | stall_entry | 4 | 0 | 4 | 2 |
| W2_D | error_entry | 8 | 2 | 8 | 1 |

Each window covers the decision immediately after an event and the following decision. Motion means a nonzero translation or rotation with physics ticks and no controller error. Windows can overlap. This diagnoses whether the policy left a hold or recovered motion. The physical scorer alone determines task progress.

## What consumed the time

| Group | Inference/turn | Sim/turn | World/turn | Image ms/turn | Wall/turn | Active wall/turn | No-ops | Longest run | No-op s/episode | Error s/episode |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 5.16 | 3.21 | 2.71 | 72.51 | 8.37 | 10.03 | 41 | 8 | 76.59 | 5.75 |
| W2_B | 3.57 | 2.67 | 2.22 | 72.21 | 6.24 | 9.31 | 82 | 30 | 140.18 | 16.19 |
| W2_C | 3.04 | 3.05 | 2.55 | 71.86 | 6.09 | 6.52 | 46 | 24 | 70.79 | 38.02 |
| W2_D | 1.82 | 3.93 | 3.40 | 72.31 | 5.75 | 4.87 | 15 | 11 | 17.27 | 84.99 |

World sums physics steps, steps with rendering and observation render calls. Images include source JPEG saving, resize/re-encoding and base64. Both are included in Sim. Active turns advanced physics without a reported error or repeated no-op. The last two columns can overlap. The longest run counts unchanged stationary requests after the initiating action.

At 35 turns the 120 s goal allows 3.43 s per turn, the 90 s goal 2.57 s and the 60 s goal 1.71 s. Non-inference time alone exceeded 120 s in 6/12 episodes. Startup and terminal scoring added 39.6 s on average. The longest stationary run was 30 turns in W2_B seed 1042.

Across 420 live requests, 420 matched the grammar and 0 failed the parser. 0 ended at the output-length limit. These are separate from physical execution and goal completion. The scorer rejected 0 early declarations.

| Group | Seed | Peak lift cm | Contact samples | Lift samples | First lift turn | Through first lift s | Inside | Supported | Released | Quiet | Longest no-op run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 42 | 0.03 | 105 | 0 | — | — | 0 | 1 | 0 | 1 | 8 |
| W2_A | 1042 | 4.50 | 239 | 231 | 19 | 148.60 | 0 | 1 | 0 | 1 | 4 |
| W2_A | 2042 | 4.46 | 250 | 133 | 14 | 98.37 | 0 | 1 | 0 | 1 | 8 |
| W2_B | 42 | 1.14 | 0 | 0 | — | — | 0 | 1 | 0 | 1 | 29 |
| W2_B | 1042 | 0.40 | 356 | 0 | — | — | 0 | 1 | 0 | 1 | 30 |
| W2_B | 2042 | 1.26 | 8 | 0 | — | — | 0 | 1 | 1 | 0 | 15 |
| W2_C | 42 | 0.62 | 81 | 0 | — | — | 0 | 1 | 0 | 1 | 2 |
| W2_C | 1042 | 1.79 | 0 | 0 | — | — | 0 | 1 | 0 | 1 | 12 |
| W2_C | 2042 | 0.84 | 296 | 0 | — | — | 0 | 1 | 0 | 1 | 24 |
| W2_D | 42 | 0.37 | 0 | 0 | — | — | 0 | 1 | 1 | 1 | 11 |
| W2_D | 1042 | 1.30 | 0 | 0 | — | — | 0 | 1 | 0 | 1 | 1 |
| W2_D | 2042 | 0.00 | 0 | 0 | — | — | 0 | 1 | 1 | 1 | 0 |

7/12 trials registered at least one bilateral contact sample. 5 of these never progressed to a qualifying lift. Contact samples use the same force thresholds as the scorer, without the height requirement.

All physical diagnostics were computed offline. A qualifying sample requires more than 1 cm of lift with both finger contact forces above 0.1 N. The first lift time sums measured step durations through the end of the turn containing the first qualifying sample. Placement requires the original inside-target, supported-height and release checks plus final speed below 0.02 m/s. Success requires both a qualifying lift and terminal placement.

### How far the banana traveled while grasped

| Group | Seed | Peak held lift cm | Closest held XY gap cm | Final XY gap cm | Opening matches on moves |
| --- | --- | --- | --- | --- | --- |
| front32 | 42 | 10.22 | 6.79 | 4.83 | — |
| W2_A | 1042 | 4.50 | 18.79 | 20.61 | 23 24 29 |
| W2_A | 2042 | 4.46 | 28.86 | 28.69 | 21 |

XY gap is the offline horizontal distance from the object center to the plate center. The held columns use qualifying lift samples only. The last column lists Wave 2 translation turns from first to last qualifying lift where the requested opening equaled a measured value strictly between 0 and 1. This coincidence does not establish why contact was lost. The successful front32 trace requested 0 throughout turns 6–20 and opened on turn 21.

## Where the latency budget goes

| Group | Turns | Requests | Images/turn | Prompt/turn | Uncached/turn | Prefix hit | TTFT/turn |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W2_A | 2–10 | 27 | 18 | 7507.07 | 1818.19 | 75.8% | 0.365 |
| W2_A | 27–35 | 27 | 93 | 33253.41 | 1846 | 94.4% | 0.682 |
| W2_B | 2–10 | 27 | 6 | 3879.30 | 1923.74 | 50.4% | 0.309 |
| W2_B | 27–35 | 27 | 6 | 6915.19 | 2055.93 | 70.3% | 0.354 |
| W2_C | 2–10 | 14 | 16.50 | 6991.07 | 1733.93 | 75.2% | 0.349 |
| W2_C | 27–35 | 22 | 93.82 | 33507.86 | 1798.77 | 94.6% | 0.673 |
| W2_D | 2–10 | 16 | 18.75 | 7735.69 | 1835.69 | 76.3% | 0.360 |
| W2_D | 27–35 | 20 | 94.05 | 33616.95 | 1776.95 | 94.7% | 0.677 |

The early and late windows exclude the first request and effort switches. The client sends the complete message array each time. A cache hit can save prefill while the request still carries all historical image bytes. The timings include transfer, server processing and any competition for GPU 6.

| Group | Decode tok/s | TTFT s/episode | Decode s/episode | World s/episode | Image s/episode | Other sim s/episode |
| --- | --- | --- | --- | --- | --- | --- |
| W2_A | 78.62 | 17.94 | 162.50 | 95.00 | 2.54 | 14.88 |
| W2_B | 79.40 | 11.39 | 113.51 | 77.86 | 2.53 | 13.11 |
| W2_C | 80.41 | 20.84 | 85.61 | 89.42 | 2.52 | 14.68 |
| W2_D | 79.15 | 21.13 | 42.39 | 118.95 | 2.53 | 16.21 |

D averaged 30.0 routine requests at 1.14 s each. They consumed 34.2 s per episode, including 15.8 s of TTFT. The 5.0 edge requests added 29.4 s. Even with thinking off, the action itself averaged 49.8 completion tokens.

The successful 22-action replay left 50.21 s for inference and other overhead, or 2.28 s per decision. Only 0.92 s per decision would remain at 90 s. The replay already exceeded 60 s. These are budgets for the reference motion sequence, not predicted closed-loop times.

## Wave 3 priorities

1. **Protect the first decision after a measured close.** Cooldown suppressed 15 of 24 opening changes. Compare the current global cooldown against separate event cooldowns that let one post-close check through. Show opening and depth deltas and ask for a visual check of grasp, lift or realignment. After two identical holds, repeat the check only if progress has not resumed. The 184 no-op turns consumed 914.5 s. Track contact-to-lift and lift-to-release rates offline.

2. **Restore key instructions during approach and carry.** Both A lifts included moving commands that matched a partial measured opening. Test one short reminder on each new turn that 0 maintains the grasp, measured width is feedback, and the banana must reach the plate before release. Include the TCP depth convention. D seed 2042 increased +Z distance from 27.84 cm to 77.71 cm by turn 10 with the gripper open. After two such increases or a new error, ask the model to recheck its direction visually. Across the matrix 44 failed turns consumed 434.8 s. Keep all action choices with the model.

3. **Test a 22-turn budget on held-out seeds.** Keep the grammar and two render updates. Compare a stable low-effort header with variable caps against D’s thinking switch. Start with 64–96 routine tokens and reserve 384 for up to three transition decisions, then measure actual TTFT and time through release. Use the same three seeds to screen, then compare the best variant with front32 on at least ten fresh paired seeds. Report placement, worst time and launch-to-score separately. Test simulator reuse only after a reset replay reproduces the original physical state and contact trace.

## Pre-checks

Both render-only warm-ups replayed the 22 actions from the historical success. Each matched all 512 telemetry samples, available signed depth readings and the terminal score exactly. The zero-extra control is the prior single-worker replay. The two new probes ran concurrently on separate GPUs, so small timing differences can reflect load.

| Extra renders | GPU | Replay s | External MAE | Wrist MAE | Opposite MAE | Opposite brightness Δ | Max depth Δ cm |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 69.28 | 5.00 | 2.91 | 11.94 | -11.16 | 0.0000 |
| 1 | 0 | 71.44 | 4.76 | 2.85 | 11.38 | -10.65 | 0.0000 |
| 2 | 2 | 69.79 | 4.55 | 2.75 | 10.86 | -10.18 | 0.0000 |

MAE is the mean absolute RGB pixel error relative to the original render on a 0–255 scale. Brightness Δ is the signed change in mean grayscale level. Two extra renders gave the smallest image difference and were used throughout. The residual brightness shift matters for interpretation. The probe excludes inference, launch and shutdown. It never enters the closed-loop scores.

vLLM 0.34.0 accepted `structured_outputs.regex` with the Qwen3 reasoning parser, both with thinking off and with low-128. The paired step 1, 6 and 16 probes used a 640×480 native-role history. Pooled decode was 85.22 tokens/s constrained and 86.13 unconstrained, a 1.0% difference. The constrained arm passed all six format checks within the 5% speed tolerance. All matrix trials used the same grammar.

| Grammar | Thinking | Valid | Requests | Mean reasoning | Decode tok/s |
| --- | --- | --- | --- | --- | --- |
| off | off | 3 | 3 | 0 | 87.34 |
| off | 128 | 2 | 3 | 114.33 | 85.82 |
| on | off | 3 | 3 | 0 | 84.97 |
| on | 128 | 3 | 3 | 112 | 85.30 |

The server tokenizer measured 37,230 tokens for a 35-turn, 105-image saved history and 7,332 with the anchor policy. The full history requires the larger context. There are two native 1280×960 external views and one 640×480 wrist view. The actual visual cost fell from 2,700 to 900 tokens per observation, a 3× reduction. Each external view alone shrank 4×.

## Protocol and audit

The 12 episodes used task 1.1.3, replace_wrist with the front32 opposite camera and seeds 42, 1042 and 2042. Each request used the first-step seed plus the zero-based turn number. The simulator ran on GPU 0 or GPU 2 with identical control limits, 120 Hz configured physics and the original telemetry cadence. Camera products and the viewport were paused only while executing an action. The video writer was closed. Each observation used two extra render-only updates plus the usual eight renders. There was no physical early stop or action repair.

Turn 1 used the exact official front32 observation prompt. Later user messages report signed +Z and −Z, measured normalized opening, previous execution OK or ERR and a short reminder. Assistant history contains only the emitted action line. The three ordered views were resampled once for each new observation at 640×480 with LANCZOS, JPEG Q90. A, C and D retained every image block. B retained the first observation and attached a temporary current block, then committed its text and action exactly once. B keeps constant visual memory. Its text grows linearly. The other three keep linear visual history per prompt. Prefix reuse reduces repeated prefill work, while resubmitting full history still grows quadratically across an episode.

A and B use low-512. C uses medium-512 at edges and low-128 otherwise. D uses low-384 at edges and thinking off otherwise. Thinking requests reserve 256 tokens after the cap. Non-thinking has 128 total. Sampling stayed at temperature 1, top-p 0.95 and top-k 20. The grammar enforces the signed pipe form, component bounds, normalized opening and 6 cm translation limit. It treats the prompt’s preferred ±60° rotation range as a hard output bound. The original simulator validator remains in place. The policy sees only RGB observations, the allowed proprioceptive values, past actions and error status.

Wave 1’s saved smoke snapshots used the same flattened single-user policy as its scored trials. They did not establish a causal advantage for multi-turn chat. Its 39 length stops and 45 parse errors were totals across all four conditions. This study tests the combined changes on three seeds per condition. It does not estimate independent causal effects or guarantee a worst-case bound beyond the observed seeds.

vLLM remains on GPU 6 with flashinfer_cutlass, FP8 KV, prefix caching, a 49,152-token limit and up to 120 images. Health and model identity were checked at 2026-12-16T03:59:13+00:00.  The parent `server.json` contains the current connection details.

The companion `wave2_summary.csv` contains trial and condition rows. Condition outcomes and error fields are counts. `wave2/requests.csv` contains every new request, token counts, cached prefix, switches, triggers, actions and step timers. `wave2/physical_checks.csv` records terminal checks. See `wave2/protocol.json` for source hashes and `wave2/grammar.jsonl`, `wave2/render_check.json` and `wave2/brightness.json` for probes.

From the repository root, run `./python.sh experiments/banana_speed/test_wave2.py` for policy tests. Run `./python.sh experiments/banana_speed/w2_audit.py` to rebuild the CSVs without inference or `./python.sh experiments/banana_speed/w2_report.py` for a full audit and report with the server running. The audit reconstructs each prompt, verifies resized JPEG hashes, committed history hashes, server token counts, allowed devices, seeds, execution errors, timings and terminal scores.
