# Wave 5 · Banana pick-and-place 1.1.3

**Official 6 cm** — No successful placement. 0/6 successful within 120 s.  
**Relaxed 10 cm** — No successful placement. 0/3 successful within 120 s.

Across the nine trials there were **4/9 qualifying lifts, 0/9 placements and 0/9 successes**. No Wave 5 condition achieved both a physical success and a worst observed time ≤120 s. The timer covers the closed loop. Launch-to-score timings are listed separately.

## What changed relative to front32 and W4_C

| Condition | Limit cm | Success /3 | Lift /3 | Place /3 | Turns | Inference s | Sim s | Mean wall s | Best success s | Worst s | All ≤120 | Success ≤120 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32_continuous | 6 | 1 | 2 | 1 | 50.67 | 766.96 | 500.44 | 1267.39 | 398.44 | 1884.40 | 0 | 0 |
| W4_C_carry512_turbo128_approach | 6 | 2 | 3 | 2 | 21.67 | 95.74 | 86.24 | 181.98 | 138.94 | 241.20 | 0 | 0 |
| W5_A_official6cm_verify | 6 | 0 | 1 | 0 | 26 | 135.90 | 99.70 | 235.60 | — | 239.07 | 0 | 0 |
| W5_B_official6cm_carry_taper | 6 | 0 | 1 | 0 | 26 | 120.82 | 114.24 | 235.06 | — | 292.16 | 0 | 0 |
| W5_C_stride10_carry_taper | 10 | 0 | 2 | 0 | 26 | 131.64 | 127.58 | 259.22 | — | 326.50 | 0 | 0 |

**Neither official variant placed.** A had the lower worst time (239.07 s versus 292.16 s). B had the lower mean by 0.53 s. Each policy lifted once. B used its 256-token taper only on seed 1042. The stride experiment allowed up to 10 cm and actually requested 6 moves over 6 cm (maximum 10.00 cm). Its score uses the same terminal criteria, but its larger action space is reported separately. The three matched seeds are a small sample.

## Successful placement episodes across all waves

| Condition | Seed | Limit cm | Success | Turns | Inference s | Sim s | Wall s | Launch to score s | Containment | ≤120 s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_C_carry512_turbo128_approach | 1042 | 6 | 1 | 18 | 71.31 | 67.63 | 138.94 | 177.56 | 100.00% | no |
| W4_C_carry512_turbo128_approach | 2042 | 6 | 1 | 19 | 78.02 | 87.78 | 165.80 | 208.97 | 98.47% | no |
| W4_B_carry640_res640_recover | 42 | 6 | 1 | 21 | 104.53 | 87.16 | 191.69 | 230.58 | 100.00% | no |
| front32_continuous | 42 | 6 | 1 | 22 | 234.73 | 163.71 | 398.44 | 449.98 est. | 100.00% | no |

Placement is the terminal mesh-containment, height, release and speed check. Success additionally requires a qualifying lift. A declaration alone earns no credit. The 120 s columns use the unrounded loop time.

## Reading the results

The fastest Wave 5 episode took 185.97 s on W5_B seed 2042 and failed. The fastest verified success remains W4_C seed 1042 at 138.94 s, 18.94 s over budget. W4_C remains the strongest tested official policy on placement count.

| Policy | Mean turns | Mean TTFT total s | Mean decode s | Inference s/turn | Sim s/turn | Wall s/turn | Turns in 120 s at average cost |
| --- | --- | --- | --- | --- | --- | --- | --- |
| W4_C | 21.67 | 8.01 | 87.70 | 4.42 | 3.98 | 8.40 | 14 |
| W5_A | 26 | 9.83 | 126.02 | 5.23 | 3.83 | 9.06 | 13 |
| W5_B | 26 | 9.86 | 110.92 | 4.65 | 4.39 | 9.04 | 13 |
| W5_C | 26 | 9.92 | 121.67 | 5.06 | 4.91 | 9.97 | 12 |

Per-turn times pool requests across seeds. The last column is arithmetic at the observed average cost. Faster or shorter trajectories can have materially different costs. Inference includes the small stream tail in addition to TTFT and decode.

**The seed 42 carry question went untested in A.** A never qualified for a lift on that seed and no visual progress cue fired. On A seeds 42 and 1042, the measured opening was at most 0.05 after a close request on 38/52 turns. All 38 got a 512-token budget. The corresponding turns took 364.27 s combined, including 232.26 s of inference. No preceding sample on those turns showed bilateral contact. W4_C had zero turns matching this closed-jaw pattern. The progress cue only targets partial openings.

A seed 2042 illustrates a separate issue. It lifted by turn 9 in 65.72 s. Turns 9–13 requested only upward translations. Peak held height reached 31.41 cm above the initial position. The banana was still held 17.23 cm from the center after 26 turns. The model made no execution errors and never requested release on a qualifying carry. A follow-up should test whether the clearance reminder can stop after the first visibly clear lift.

| Policy | Closed turns | Of those with contact | Closed time s | Candidates | Candidates with contact | Already lifted | Progress cues | Taper turns | Taper near cap |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_C | 0 | 0 | 0 | 44 | 40 | 39 | 0 | 0 | 0 |
| W5_A | 38 | 0 | 364.27 | 21 | 18 | 17 | 9 | 0 | 0 |
| W5_B | 17 | 2 | 169.75 | 25 | 14 | 7 | 10 | 5 | 5 |
| W5_C | 27 | 0 | 260.66 | 25 | 16 | 15 | 13 | 6 | 4 |

Closed means preceding request ≤0.10 and measured opening ≤0.05. Contact and lift columns use the latest pre-action telemetry sample. Counts and time are totals across seeds. A closed-jaw reading can warn of a missed grasp, though contact remains possible.

**Progress checks and tapering.** The model saw 32 visual progress questions. After 6 preceding moves that widened the gap by more than 0.5 cm, 3 immediate responses narrowed it by more than 0.5 cm. Of 11 tapered requests, 9 used at least 255 reasoning tokens. On B seed 1042, the gap increased on the 256-token turn 12 and decreased after turn 13 restored 512 following a sign change. The qualifying lift ended on turn 15. A change in direction or a near-cap finish alone cannot diagnose the failure.

**Use of the 10 cm option.** In C, 6/68 translations exceeded 6 cm. 0 of those were on holding-candidate turns. On seed 2042, C requested 10 cm on each of the first two turns, but the first qualifying lift came on turn 17 at 155.91 s. It ended still holding the banana at 12.24 cm from the plate center. The largest carry command in that episode was 5 cm.

On C seed 42 the first lateral move reduced the sampled gap to 25.1 cm. The next move took it back to 29.1 cm. Turn 9 reversed direction again and reduced the gap to 25.3 cm. The trial reached a closest held gap of 14.98 cm, then lost the lift and finished with 7.69% containment. The five error turns cost 89.77 s in total.

### Priorities for the next controlled test

1. Test a brief visual grasp check when the last close command leaves almost no opening. Ask the model to confirm the banana moved with the jaws before continuing, and to reopen and realign if it did not. Use only images and measured opening.

2. Keep the 6 cm action space and retest W4_C with one change at a time. Separate the cue from transit scheduling and compare against a contemporaneous paused-render control. The replay gives no speed reason to prefer forced non-rendering steps.

3. On matched carry snapshots, compare 256 and 512 reasoning tokens on the same image history. Measure whether the commanded direction improves and whether the model can make longer, visually verified translations. Validate the chosen setting in new closed-loop seeds with the original scorer.

## Step 0 · Pure-physics transit on GPU 0

The 22-turn front32 replay passed the exactness gate. The reference two-frame warm-up replay took 69.79 s. The new replay took **76.31 s**, a 0.915× speed ratio and 9.3% increase in wall time. The stated gate was exactness, so all nine trials used pure-physics transit. Timings compare separate runs and can vary with machine load.

| Check | Observed |
| --- | --- |
| All telemetry samples identical | 512/512 |
| Controller ticks and 120 Hz substeps | 4,086 ticks and 7,149 substeps, matched on every turn |
| Official success / lift / placement | 1 / 1 / 1 |
| Maximum TCP-Z depth difference | 0.0000 cm, 0 availability changes |
| Observation schedule | 2 warm-up + 8 capture renders. Telemetry every eighth controller tick. |
| external.jpg MAE /255 | 4.54556 (prior 4.54700) |
| wrist_tcp.jpg MAE /255 | 2.75568 (prior 2.75427) |
| external_opposite.jpg MAE /255 | 10.85278 (prior 10.86140) |

Image differences are mean absolute RGB errors relative to the original front32 frames. Comparability allowed at most 1/255 extra mean error per view over the saved two-frame run.

| Replay | Physics-only calls | Render-step calls | Physics-only s | Combined s | World steps s | Observe renders s | Wall s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| paused_warmup_2 | 3065 | 1021 | 26.28 | 29.34 | 55.62 | 5.56 | 69.79 |
| pure_physics | 7149 | 0 | 62.00 | 0 | 62.00 | 5.59 | 76.31 |

A combined render step at 30 Hz advanced four 120 Hz substeps. Substituting one non-rendering call would have dropped three substeps. The replay instead made four calls at each such tick, leaving the controller and telemetry updates unchanged. That removed all 1,021 transit render calls and required 3,063 more world calls. The combined timer included physics. Treating it all as removable rendering had overstated the savings.

| Condition | Turns | Substeps/turn | World step ms/substep | Sim s/turn |
| --- | --- | --- | --- | --- |
| W4_C | 65 | 436.40 | 7.17 | 3.98 |
| W5_A | 78 | 463.19 | 6.58 | 3.83 |
| W5_B | 78 | 450.96 | 7.97 | 4.39 |
| W5_C | 78 | 462.23 | 8.88 | 4.91 |

The closed-loop rows pool all three seeds. Their action sequences and machine load differ. The replay above is the controlled comparison.

## Wave 5 trials

| Policy | Seed | GPU | Success | Lift | Place | Turns | No-op | Parse | Joint | IK | Cache | TTFT s | Reason tokens | Inference s | Sim s | Wall s | ≤120 | Launch to score s | Exit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W5_A | 42 | 0 | 0 | 0 | 0 | 26 | 1 | 0 | 0 | 0 | 86.0% | 0.376 | 362.69 | 142.54 | 92.00 | 234.55 | 0 | 275.20 | step_limit |
| W5_A | 1042 | 2 | 0 | 0 | 0 | 26 | 0 | 0 | 1 | 0 | 86.2% | 0.371 | 346.04 | 138.56 | 94.61 | 233.18 | 0 | 272.17 | step_limit |
| W5_A | 2042 | 2 | 0 | 1 | 0 | 26 | 0 | 0 | 0 | 0 | 85.3% | 0.388 | 305.46 | 126.58 | 112.49 | 239.07 | 0 | 277.67 | step_limit |
| W5_B | 42 | 0 | 0 | 0 | 0 | 26 | 0 | 0 | 3 | 0 | 86.4% | 0.376 | 311.58 | 125.19 | 101.86 | 227.05 | 0 | 266.69 | step_limit |
| W5_B | 1042 | 2 | 0 | 1 | 0 | 26 | 1 | 0 | 3 | 0 | 85.0% | 0.394 | 330.54 | 135.74 | 156.42 | 292.16 | 0 | 332.04 | step_limit |
| W5_B | 2042 | 0 | 0 | 0 | 0 | 26 | 1 | 0 | 0 | 0 | 86.8% | 0.367 | 239.38 | 101.54 | 84.44 | 185.97 | 0 | 224.84 | step_limit |
| W5_C | 42 | 2 | 0 | 1 | 0 | 26 | 1 | 0 | 5 | 0 | 87.7% | 0.379 | 355.42 | 141.81 | 184.69 | 326.50 | 0 | 365.39 | step_limit |
| W5_C | 1042 | 0 | 0 | 0 | 0 | 26 | 0 | 0 | 0 | 0 | 86.2% | 0.371 | 282.38 | 116.59 | 89.18 | 205.77 | 0 | 244.89 | step_limit |
| W5_C | 2042 | 0 | 0 | 1 | 0 | 26 | 2 | 0 | 1 | 0 | 85.3% | 0.394 | 339.19 | 136.52 | 108.88 | 245.39 | 0 | 284.15 | step_limit |

| Policy | Seed | Lift turn | Through lift s | Closest held cm | Peak held cm | Final gap cm | Containment | Inside | Supported | Released | Quiet | Max cm | Moves >6 cm | Cue turns | Taper turns |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W5_A | 42 | — | — | — | — | 22.35 | 0.00% | 0 | 1 | 1 | 1 | 6.00 | 0 | 0 | 0 |
| W5_A | 1042 | — | — | — | — | 34.73 | 0.00% | 0 | 1 | 0 | 1 | 6.00 | 0 | 0 | 0 |
| W5_A | 2042 | 9 | 65.72 | 17.19 | 31.41 | 17.23 | 0.00% | 0 | 0 | 0 | 0 | 5.00 | 0 | 9 | 0 |
| W5_B | 42 | — | — | — | — | 33.11 | 0.00% | 0 | 1 | 0 | 1 | 6.00 | 0 | 0 | 0 |
| W5_B | 1042 | 8 | 69.06 | 23.91 | 11.53 | 20.20 | 0.00% | 0 | 1 | 0 | 1 | 6.00 | 0 | 10 | 5 |
| W5_B | 2042 | — | — | — | — | 30.52 | 0.00% | 0 | 1 | 1 | 1 | 6.00 | 0 | 0 | 0 |
| W5_C | 42 | 6 | 52.64 | 14.98 | 3.95 | 16.16 | 7.69% | 0 | 1 | 1 | 1 | 10.00 | 3 | 9 | 3 |
| W5_C | 1042 | — | — | — | — | 31.35 | 0.00% | 0 | 1 | 0 | 1 | 7.00 | 1 | 0 | 0 |
| W5_C | 2042 | 17 | 155.91 | 12.24 | 12.71 | 12.24 | 39.80% | 0 | 0 | 0 | 0 | 10.00 | 2 | 4 | 3 |

Lift means both fingers exceeded 0.1 N while banana height rose by more than 1 cm. Closest held gap is the minimum horizontal distance from banana reference point to plate center over those samples. A blank or dash means no qualifying sample. Through-lift time sums measured steps to the end of the first qualifying turn. Placement needs ≥75% mesh containment under the original rim test, supported height, release and speed below 0.02 m/s. All pose and contact calculations are offline only.

## Visual progress and budget use

| Policy | Candidates | Cue eligible | Cues | After worsening | Next closer | Next worse | Held lateral | Closer | Worse | Mean move cm | Moves >6 cm | Held >6 cm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_C | 44 | 28 | 0 | 12 | 0 | 9 | 28 | 15 | 12 | 4.36 | 0 | 0 |
| W5_A | 21 | 9 | 9 | 2 | 0 | 1 | 10 | 7 | 2 | 3.76 | 0 | 0 |
| W5_B | 25 | 10 | 10 | 3 | 2 | 1 | 5 | 4 | 1 | 3.47 | 0 | 0 |
| W5_C | 25 | 13 | 13 | 1 | 1 | 0 | 10 | 8 | 1 | 4.09 | 6 | 0 |

Eligibility means an observable holding candidate after a requested lateral component ≥1.5 cm. W4_C eligibility is retrospective. After worsening counts eligible turns after an increase in XY gap >0.5 cm. The next two columns describe the immediate response, treating changes within ±0.5 cm as neutral. Held lateral moves require qualifying lift at both sampled endpoints and nonzero lateral translation. Boundary samples can precede the controller boundary by up to seven ticks. These diagnostic gaps never entered a prompt.

| Policy | Cap | Turns | Holding | Near cap | Mean reasoning | Inference s/turn | Sim s/turn | Cache | TTFT s | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W4_C | 128 | 11 | 0 | 10 | 124.64 | 2.39 | 3.51 | 63.3% | 0.282 | 1 |
| W4_C | 512 | 54 | 44 | 12 | 310.98 | 4.83 | 4.08 | 85.0% | 0.387 | 0 |
| W5_A | 128 | 12 | 0 | 10 | 121.25 | 2.43 | 3.46 | 67.6% | 0.279 | 0 |
| W5_A | 512 | 66 | 21 | 29 | 377.48 | 5.74 | 3.90 | 86.9% | 0.396 | 1 |
| W5_B | 128 | 12 | 0 | 9 | 120.33 | 2.25 | 3.48 | 67.6% | 0.279 | 0 |
| W5_B | 256 | 5 | 5 | 5 | 255 | 4.36 | 5.54 | 86.6% | 0.424 | 0 |
| W5_B | 512 | 61 | 20 | 18 | 331.15 | 5.14 | 4.48 | 87.2% | 0.395 | 6 |
| W5_C | 128 | 13 | 0 | 11 | 124.08 | 2.51 | 3.94 | 72.7% | 0.295 | 1 |
| W5_C | 256 | 6 | 6 | 4 | 247 | 4.15 | 7.36 | 89.1% | 0.416 | 1 |
| W5_C | 512 | 59 | 19 | 24 | 378.08 | 5.72 | 4.87 | 87.4% | 0.397 | 4 |

Near cap means reported reasoning tokens ≥ budget − 1. It is a proxy for possible truncation. Tiers select different types of moves. Their observed times cannot isolate the causal effect of the budget.

Of the six official Wave 5 starts compared with W4_C, 6/6 had identical first-turn text and request settings. 0/18 resized JPEGs were byte-identical. 5/6 first actions differed before the progress cue could fire. Matched seeds do not guarantee identical image inputs.

The request audit checked **234** Wave 5 turns. 234 replies matched the grammar and 0 ended on length. The audit rebuilt each native history, checked the rendered prefix and image hashes, reproduced the observable policy decisions and reconciled the streamed timing and token counters.

## All 18 conditions

| Condition | Success | Lift | Place | Turns | No-op | Parse | Joint | Cache | TTFT s | Reason tokens | Inference s | Sim s | Mean s | Best s | Worst s | ≤120 | Success ≤120 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32_continuous | 1 | 2 | 1 | 50.67 | 40.1% | 0 | 46 | — | 3.580 | 810.63 | 766.96 | 500.44 | 1267.39 | 398.44 | 1884.40 | 0 | 0 |
| C1_mem_recent1_xhigh | 0 | 3 | 0 | 40 | 27.5% | 12 | 30 | 0.0% | 0.960 | 2000.33 | 1091.16 | 281.51 | 1372.67 | 1333.91 | 1417.86 | 0 | 0 |
| C2_mem_recent1_nothink | 0 | 0 | 0 | 40 | 18.3% | 1 | 50 | 0.0% | 0.936 | 0.00 | 62.54 | 303.97 | 366.51 | 331.06 | 389.11 | 0 | 0 |
| C3_mem_recent1_low256 | 0 | 0 | 0 | 35 | 6.7% | 13 | 44 | 0.0% | 0.919 | 248.71 | 168.74 | 264.09 | 432.83 | 273.67 | 517.73 | 0 | 0 |
| C4_adaptive_v1 | 0 | 0 | 0 | 40 | 7.5% | 19 | 37 | 0.0% | 0.931 | 317.46 | 229.74 | 252.71 | 482.45 | 448.14 | 500.33 | 0 | 0 |
| W2_A_lowres640_multiturn_low | 0 | 2 | 0 | 35 | 39.0% | 0 | 1 | 90.7% | 0.513 | 315.12 | 180.50 | 112.42 | 292.92 | 256.51 | 325.95 | 0 | 0 |
| W2_B_anchor_text_multiturn_low | 0 | 0 | 0 | 35 | 78.1% | 0 | 3 | 64.6% | 0.326 | 207.55 | 124.96 | 93.49 | 218.45 | 179.04 | 274.90 | 0 | 0 |
| W2_C_lowres640_adaptive_edge | 0 | 0 | 0 | 35 | 43.8% | 0 | 11 | 86.5% | 0.596 | 146.78 | 106.52 | 106.62 | 213.14 | 180.88 | 229.35 | 0 | 0 |
| W2_D_lowres640_adaptive_turbo | 0 | 0 | 0 | 35 | 14.3% | 0 | 28 | 86.4% | 0.604 | 46.90 | 63.61 | 137.69 | 201.30 | 178.81 | 230.81 | 0 | 0 |
| W3_A_low512_holdfix | 0 | 1 | 0 | 30 | 12.2% | 0 | 24 | 89.7% | 0.476 | 351.44 | 164.56 | 160.48 | 325.04 | 262.76 | 368.87 | 0 | 0 |
| W3_B_prefixsafe_med_adaptive | 0 | 1 | 0 | 22 | 9.1% | 0 | 7 | 89.0% | 0.458 | 227.47 | 85.74 | 108.10 | 193.84 | 46.79 | 316.95 | 1 | 0 |
| W3_C_res512_prefixsafe_adaptive | 0 | 2 | 0 | 30 | 42.2% | 0 | 15 | 87.9% | 0.399 | 189.28 | 101.54 | 109.70 | 211.24 | 174.67 | 271.14 | 0 | 0 |
| W4_A_carry_aware_512 | 0 | 2 | 0 | 26 | 3.8% | 0 | 22 | 86.4% | 0.368 | 252.26 | 107.91 | 121.70 | 229.61 | 198.45 | 258.22 | 0 | 0 |
| W4_B_carry640_res640_recover | 1 | 3 | 1 | 22.33 | 0.0% | 0 | 1 | 87.1% | 0.435 | 277.42 | 101.11 | 99.37 | 200.49 | 148.79 | 260.97 | 0 | 0 |
| W4_C_carry512_turbo128_approach | 2 | 3 | 2 | 21.67 | 0.0% | 0 | 1 | 83.6% | 0.370 | 279.45 | 95.74 | 86.24 | 181.98 | 138.94 | 241.20 | 0 | 0 |
| W5_A_official6cm_verify | 0 | 1 | 0 | 26 | 1.3% | 0 | 1 | 85.8% | 0.378 | 338.06 | 135.90 | 99.70 | 235.60 | 233.18 | 239.07 | 0 | 0 |
| W5_B_official6cm_carry_taper | 0 | 1 | 0 | 26 | 2.6% | 0 | 6 | 86.1% | 0.379 | 293.83 | 120.82 | 114.24 | 235.06 | 185.97 | 292.16 | 0 | 0 |
| W5_C_stride10_carry_taper | 0 | 2 | 0 | 26 | 3.8% | 0 | 6 | 86.4% | 0.382 | 325.67 | 131.64 | 127.58 | 259.22 | 205.77 | 326.50 | 0 | 0 |

Each policy has three seeds. Outcomes and errors are totals. Turns and times are episode means unless specified. No-ops are stationary repeats divided by turns. Prefix reuse is total cached tokens divided by total prompt tokens including cold turns. The baseline lacks cache counters. TTFT and reasoning tokens average over requests. Best and worst include failures. The master CSV separately gives the fastest successful time.

Turn limits were 65 for front32, then 40, 35, 30, 28 and 26. Waves 2–4 used paused camera products, and Wave 5 also disabled transit render ticks. Historical conditions used a 6 cm prompt over a 12 cm simulator limit. A Wave 1 C2 action exceeded 6 cm. The restricted frontier excludes that condition and W5_C. The original front32 trial logs contain no translation above 6 cm.

| Objective | All conditions | Restricted to observed ≤6 cm and a 6 cm prompt |
| --- | --- | --- |
| Success vs mean time | W4_C | W4_C |
| Success vs worst time | W2_C, W4_C | W2_C, W4_C |

A point is on a frontier if no other condition has at least as many successes and no greater time, with a strict improvement in one measure. A failed policy can lie on a timing frontier. Worst time is the observed maximum of three episodes.

## Implementation and verification

Isaac ran on GPUs 0 and 2. Each condition used seeds 42, 1042 and 2042 with a 26-turn cap, replace_wrist and the front32 opposite view. The Qwen3.8-27B-NVFP4-RTX5090 server stayed on GPU 6. Each turn appended the new user message and assistant action. Three 512×384 LANCZOS JPEG Q90 views added 576 visual tokens per turn. Medium effort and enabled thinking stayed fixed, with a 256-token action reserve beyond the thinking budget.

A and B use the original user prompt and enforce the 6 cm translation limit in both the grammar and simulator. C changes the prompt, grammar and simulator limit to 10 cm and requests corrections ≤3 cm near grasp or release. The smaller corrections are advice. The maximum stride is enforced. No physical scoring, camera or motion-duration setting was changed.

All policies use W4_C hold, clearance, stationary-repeat and error reminders. A holding candidate requires the prior gripper request ≤0.10 and measured opening strictly between 0.05 and 0.85. A candidate receives the extra visual progress question if the preceding command satisfies hypot(dx,dy) × distance_cm ≥1.5 cm. This uses requested motion, never a ground-truth pose or measured goal gap.

A retains W4_C’s 512 cap for every holding candidate, turn 1, the ≤4 cm entry after being above 4 cm (rearming above 6 cm), a measured opening change ≥0.08, a failed command or two stationary commands with the same gripper request. A routine 128 cap requires known TCP-Z above 5 cm, opening ≥0.85 and no trigger. The other cases receive 512.

B and C taper a continuing hold to 256 after the first three consecutive candidate turns. They protect the first visual progress question at 512 even if lifting delayed it, as well as a strict X or Y sign reversal on the latest lateral request relative to the previous lateral request in the same hold. A stationary repeat or other high-priority event also restores 512. The streak resets when the holding signal clears.

Loop time covers first observation through exit. Sim equals loop time minus streamed inference, including host control and image work. Launch to score adds startup, final capture and evaluation. Baseline launch time is estimated. Only the terminal physical result determines the outcome. The separate warm-up replay contributes no scored trials.

The GPU 6 server returned HTTP 200 at 2026-12-16T07:27:38+00:00. vLLM and the existing Unix socket remained active. See [server metadata](server.json).

### Data and reproducibility

[Wave 5 trial and condition summary](wave5_summary.csv) · [18-condition comparison](wave5/master_pareto.csv) · [54 trials](wave5/all_trials.csv) · Placements (`wave5/placements.csv`) · [Physical checks](wave5/physical_checks.csv)

[Replay check](wave5/sim_render_false_check.json) · Replay timers (`wave5/replay_profile.csv`) · Episode timing (`wave5/wall_profile.csv`) · [Requests](wave5/requests.csv) · Budget use (`wave5/budget_profile.csv`) · Progress (`wave5/progress.csv`) · Observable signals (`wave5/observable_phases.csv`) · Action diagnostics (`wave5/action_diagnostics.csv`) · First-turn checks (`wave5/first_turn_checks.csv`) · [Protocol](wave5/protocol.json)

To regenerate, run ./python.sh experiments/banana_speed/w5_report.py from the repository root with the recorded server active. The runner and checks are confined to experiments/banana_speed.


> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
