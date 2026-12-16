# Banana 1.1.3 · Wave 1 speed study

**0/4 conditions met the 120 s worst-case target.** 0/12 trials finished in 120 s and 0/12 in 60 s. No Wave 1 trial completed a physically successful placement. The reference achieved 1/3 successes and 2/3 lifts. Keep front32 as the reference until a faster policy also demonstrates placement. The lowest mean wall time was C2 at 366.5 s, with a worst case of 389.1 s.

Peak prompt length fell from 226,697 to 9,445 tokens across all new runs. At most six images enter one request. Visual input per turn is constant and cumulative image count is linear. The complete text log grows linearly per turn, so cumulative text submission is still quadratic. Prefix caching cannot be assumed to remove this cost.

## Results across three seeds

Success, lift and place are counts out of three. Turns, errors and episode seconds are arithmetic means. No-op rate, TTFT and reasoning are pooled over turns. Peak prompt and worst wall are maxima. All timing fields use seconds.

| Condition | Success | Lift | Place | Turns | No-op | Errors | Inference s | Sim s | Wall s | TTFT/turn s | Reasoning tokens/turn | Peak prompt | Termination | Worst wall s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32_continuous | 1 | 2 | 1 | 50.667 | 40.1% | 15.333 | 766.957 | 500.437 | 1267.394 | 3.580 | 810.632 | 226,697 | 1xmodel_declared_done 2xstep_limit | 1884.398 |
| C1_mem_recent1_xhigh | 0 | 3 | 0 | 40 | 27.5% | 14 | 1091.158 | 281.512 | 1372.669 | 0.960 | 2000.325 | 9,270 | 3xstep_limit | 1417.859 |
| C2_mem_recent1_nothink | 0 | 0 | 0 | 40 | 18.3% | 17.667 | 62.537 | 303.974 | 366.511 | 0.936 | 0 | 9,445 | 3xstep_limit | 389.111 |
| C3_mem_recent1_low256 | 0 | 0 | 0 | 35 | 6.7% | 19 | 168.738 | 264.087 | 432.826 | 0.919 | 248.714 | 9,321 | 1xmodel_declared_done 2xstep_limit | 517.734 |
| C4_adaptive_v1 | 0 | 0 | 0 | 40 | 7.5% | 19 | 229.738 | 252.708 | 482.446 | 0.931 | 317.458 | 9,285 | 3xstep_limit | 500.328 |

## Individual trials

| Group | Seed | Success | Lift | Place | Turns | No-op | Errors | Inference s | Sim s | Wall s | TTFT/turn s | Reasoning tokens/turn | Peak prompt | Termination |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32 | 42 | 1 | 1 | 1 | 22 | 31.8% | 0 | 234.727 | 163.712 | 398.440 | 1.506 | 691 | 91,983 | model_declared_done |
| front32 | 1042 | 0 | 1 | 0 | 65 | 58.5% | 10 | 869.449 | 649.896 | 1519.345 | 3.859 | 639.600 | 226,528 | step_limit |
| front32 | 2042 | 0 | 0 | 0 | 65 | 24.6% | 36 | 1196.696 | 687.702 | 1884.398 | 4.002 | 1022.154 | 226,697 | step_limit |
| C1 | 42 | 0 | 1 | 0 | 40 | 17.5% | 17 | 1099.757 | 318.102 | 1417.859 | 0.967 | 1999.575 | 9,223 | step_limit |
| C1 | 1042 | 0 | 1 | 0 | 40 | 30.0% | 13 | 1082.999 | 250.914 | 1333.913 | 0.922 | 2008.775 | 9,232 | step_limit |
| C1 | 2042 | 0 | 1 | 0 | 40 | 35.0% | 12 | 1090.717 | 275.519 | 1366.236 | 0.993 | 1992.625 | 9,270 | step_limit |
| C2 | 42 | 0 | 0 | 0 | 40 | 25.0% | 20 | 60.560 | 318.800 | 379.360 | 0.917 | 0 | 9,431 | step_limit |
| C2 | 1042 | 0 | 0 | 0 | 40 | 12.5% | 14 | 64.457 | 266.603 | 331.061 | 0.948 | 0 | 9,423 | step_limit |
| C2 | 2042 | 0 | 0 | 0 | 40 | 17.5% | 19 | 62.594 | 326.517 | 389.111 | 0.943 | 0 | 9,445 | step_limit |
| C3 | 42 | 0 | 0 | 0 | 25 | 20.0% | 8 | 119.724 | 153.946 | 273.669 | 0.913 | 244.560 | 8,286 | model_declared_done |
| C3 | 1042 | 0 | 0 | 0 | 40 | 5.0% | 22 | 190.547 | 316.528 | 507.075 | 0.892 | 251.225 | 9,321 | step_limit |
| C3 | 2042 | 0 | 0 | 0 | 40 | 0.0% | 27 | 195.945 | 321.789 | 517.734 | 0.950 | 248.800 | 9,165 | step_limit |
| C4 | 42 | 0 | 0 | 0 | 40 | 10.0% | 22 | 217.173 | 281.696 | 498.869 | 0.943 | 287.650 | 9,204 | step_limit |
| C4 | 1042 | 0 | 0 | 0 | 40 | 0.0% | 15 | 228.802 | 271.526 | 500.328 | 0.931 | 315.975 | 9,285 | step_limit |
| C4 | 2042 | 0 | 0 | 0 | 40 | 12.5% | 20 | 243.240 | 204.901 | 448.141 | 0.919 | 348.750 | 9,012 | step_limit |

No-op means an incomplete action with zero translation and rotation and the same requested gripper setting as the previous parsed action. The first action and completion declarations are excluded from the numerator. All turns count in the denominator. This recovers 61/152 (40.1%) for front32. Errors include invalid replies and controller failures. No action was substituted or retried to obtain a better answer.

### How far the lifts progressed

C1 qualified for a grasped lift on all three seeds. Peak object lift ranged from 1.39 to 3.21 cm, compared with 10.22 cm for the successful reference seed. No C1 trial ended inside the target or with a released gripper. A qualifying sample is sufficient for the lift metric. Sustained carry is a separate challenge.

| Group | Seed | Peak lift cm | Qualifying samples | Inside | Height | Released | Speed < 0.02 m/s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| front32 | 42 | 10.22 | 263 | 1 | 1 | 1 | 1 |
| front32 | 1042 | 5.21 | 581 | 0 | 0 | 0 | 0 |
| C1 | 42 | 3.21 | 76 | 0 | 1 | 0 | 0 |
| C1 | 1042 | 2.80 | 33 | 0 | 1 | 0 | 1 |
| C1 | 2042 | 1.39 | 13 | 0 | 1 | 0 | 1 |

The table shows only trials with a qualifying lift or placement. All terminal checks, measured speeds and final goal errors are in `terminal_checks.csv`. These measurements were used only for offline evaluation.

## Where time went

The matched wall clock runs from entry into the closed loop through the final action and evaluation. It excludes Kit startup, initial scene preparation, the final snapshot and teardown. Launch-to-score includes setup and the terminal capture, through scoring. The reference logs lack comparable launch-to-score and internal simulation timers.

| Group | Seed | TTFT sum | Decode | Stream tail | Inference | Sim | Wall | Launch to score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32 | mean | 181.374 | 585.421 | 0.163 | 766.957 | 500.437 | 1267.394 | — |
| front32 | 42 | 33.139 | 201.542 | 0.047 | 234.727 | 163.712 | 398.440 | — |
| front32 | 1042 | 250.857 | 618.410 | 0.182 | 869.449 | 649.896 | 1519.345 | — |
| front32 | 2042 | 260.125 | 936.312 | 0.259 | 1196.696 | 687.702 | 1884.398 | — |
| C1 | mean | 38.412 | 1052.675 | 0.071 | 1091.158 | 281.512 | 1372.669 | 1412.980 |
| C1 | 42 | 38.661 | 1061.024 | 0.073 | 1099.757 | 318.102 | 1417.859 | 1460.433 |
| C1 | 1042 | 36.873 | 1046.062 | 0.065 | 1082.999 | 250.914 | 1333.913 | 1373.454 |
| C1 | 2042 | 39.703 | 1050.939 | 0.074 | 1090.717 | 275.519 | 1366.236 | 1405.053 |
| C2 | mean | 37.445 | 24.984 | 0.108 | 62.537 | 303.974 | 366.511 | 407.558 |
| C2 | 42 | 36.679 | 23.766 | 0.116 | 60.560 | 318.800 | 379.360 | 419.949 |
| C2 | 1042 | 37.922 | 26.430 | 0.105 | 64.457 | 266.603 | 331.061 | 373.005 |
| C2 | 2042 | 37.733 | 24.756 | 0.104 | 62.594 | 326.517 | 389.111 | 429.719 |
| C3 | mean | 32.160 | 136.519 | 0.059 | 168.738 | 264.087 | 432.826 | 472.641 |
| C3 | 42 | 22.830 | 96.861 | 0.032 | 119.724 | 153.946 | 273.669 | 312.544 |
| C3 | 1042 | 35.665 | 154.797 | 0.085 | 190.547 | 316.528 | 507.075 | 546.672 |
| C3 | 2042 | 37.985 | 157.900 | 0.060 | 195.945 | 321.789 | 517.734 | 558.707 |
| C4 | mean | 37.243 | 192.427 | 0.069 | 229.738 | 252.708 | 482.446 | 522.235 |
| C4 | 42 | 37.714 | 179.390 | 0.069 | 217.173 | 281.696 | 498.869 | 538.950 |
| C4 | 1042 | 37.254 | 191.485 | 0.064 | 228.802 | 271.526 | 500.328 | 540.280 |
| C4 | 2042 | 36.760 | 206.407 | 0.073 | 243.240 | 204.901 | 448.141 | 487.475 |

TTFT includes client serialization, queueing, image processing at the server, prefill and first output. Decode is first-to-last streamed token including reasoning and the final action. Stream tail runs until request completion. Their sum is inference. Sim is wall minus inference, including sensors, controller, physics, rendering, recording and host work. Rounded components may differ slightly from displayed totals.

### Per-turn timing

| Group | TTFT | Decode | Inference | Sim | Wall | JPEG + base64 | World calls | Other non-inference | Decode tok/s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32 | 3.580 | 11.554 | 15.137 | 9.877 | 25.014 | — | — | — | 74.551 |
| C1 | 0.960 | 26.317 | 27.279 | 7.038 | 34.317 | 0.014 | 5.917 | 1.106 | 78.165 |
| C2 | 0.936 | 0.625 | 1.563 | 7.599 | 9.163 | 0.015 | 6.198 | 1.387 | 79.331 |
| C3 | 0.919 | 3.901 | 4.821 | 7.545 | 12.366 | 0.014 | 6.232 | 1.300 | 78.956 |
| C4 | 0.931 | 4.811 | 5.743 | 6.318 | 12.061 | 0.014 | 5.049 | 1.255 | 78.814 |

World calls measure physics-only steps, steps with rendering and the eight observation renders. Steps with rendering also advance physics. The timers cannot isolate just GPU render kernels. JPEG covers all saved camera files, base64 covers the three new model inputs and resize was zero. Other non-inference includes depth processing, control, telemetry, recording, evaluation and file I/O. Capture and execute in the CSV are inclusive timers and overlap these components.

### Isolated and concurrent Isaac profiles

The timing probe replayed the same first four baseline approach actions in each fresh simulator, without inference. Both paired workers waited at a barrier. All three replays advanced the same sequence of physics substep counts. Numbers are seconds per action, including the first capture.

| Mode | GPU | Wall | JPEG + base64 | Observation render | Physics-only steps | Steps with render | Execute incl. world steps |
| --- | --- | --- | --- | --- | --- | --- | --- |
| solo | 0 | 6.045 | 0.017 | 0.268 | 1.074 | 2.981 | 5.116 |
| paired | 0 | 6.304 | 0.022 | 0.267 | 1.214 | 3.343 | 5.591 |
| paired | 2 | 6.455 | 0.022 | 0.232 | 1.191 | 3.406 | 5.642 |

Two concurrent lanes delivered 1.87× the solo throughput across the measured interval. We used GPU 0 and GPU 2 concurrently with separate eight-core CPU sets, one Isaac process per GPU and one shared server on GPU 6. The sample covers approach motions only. Later actions have different execution costs.

### Additional simulator test outside the 12 trials

On GPU 0 we replayed the 22 recorded actions of the successful reference trial, pausing camera and viewport updates during execution and omitting transit video. Observation renders, controller calls and telemetry continued as usual. On the first four matched approach actions, stock took 24.18 s and this variant took 11.36 s (2.13× speedup). All four physics substep counts matched. The full replay took 69.28 s excluding inference and setup. All 512 telemetry samples matched the historical trace exactly and the physical scorer confirmed the recorded success.

For this specific trajectory, the 120 s target would leave 50.72 s for inference and other loop overhead, or 2.31 s per turn. The replay alone exceeded 60 s. A live policy must also reproduce efficient movement and reliable release.

Mean absolute image differences against the saved reference on the 0–255 scale were external.jpg 5.00, wrist_tcp.jpg 2.91, external_opposite.jpg 11.94. Depth availability differed on 0 half-axes. The largest absolute difference between available signed depths was 0.0000 cm. This single open-loop replay measures cost and trace agreement only. It does not count as model success. See `profile/observe_only_render/gpu0/comparison.json`.

### Model controls and prefix cache

Single-stream decode pooled **87.84 tokens/s** after the first chunk. The test replayed front32 seed 42 observations 1, 6 and 16, in that order, with their available past actions. It excluded warm-up and used the same parser and motion limits as the trial loop. TTFT here includes repeated inputs and warm prefix hits.

| Mode | Valid | Reasoning tokens in step order | Close tokens | Mean TTFT s | Mean decode s | Decode tok/s |
| --- | --- | --- | --- | --- | --- | --- |
| off | 3/3 | 0, 0, 0 | 0 | 0.737 | 0.550 | 89.113 |
| low 64 | 3/3 | 63, 63, 63 | 3 | 0.479 | 1.299 | 87.760 |
| low 128 | 3/3 | 127, 127, 127 | 3 | 0.249 | 2.022 | 88.046 |
| low 256 | 3/3 | 255, 138, 129 | 3 | 0.228 | 2.559 | 87.916 |
| low 384 | 3/3 | 383, 138, 129 | 3 | 0.251 | 3.061 | 87.449 |

Each thinking response contained one native `</think>` token (ID 248069) before its action. Some responses ended reasoning early. At a binding cap, the close took the last budget slot. Non-thinking used no generated close and passed all three snapshots, so it became the routine C4 mode. A format pass does not establish control quality.

Adding the initial observation on steps 3–5 cost 2,718 more prompt tokens every time. The anchored requests reported 0, 0, 1600 cached tokens, respectively. Mean TTFT was 0.826 s without and 0.890 s with the anchor. These are three warm, interleaved pairs. We omitted the anchor throughout Wave 1.

## Diagnostics

**Same seed and turn count.** Over the first 22 turns of seed 42, C1 reduced submitted prompt tokens from 1,057,799 to 162,737 and summed TTFT from 33.1 to 19.7 s. Reasoning grew from 15,202 to 43,810 tokens and decode from 201.5 to 577.3 s. The reference had no execution errors through placement. C1 incurred 10 errors in the same window and ultimately lifted without placing. See `matched_prefix.csv` for all 12 paired prefixes. The compared trajectories diverged after the initial observation.

| Group | Turns | No-ops | Parse errors | Joint errors | IK errors | Other errors | Length stops | At reasoning cap | Prompt/turn ≤40 | TTFT/turn ≤40 | Inference/turn ≤40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front32 | 152 | 61 | 0 | 46 | 0 | 0 | 0 | 0 | 77572.696 | 2.022 | 13.721 |
| C1 | 120 | 33 | 12 | 30 | 0 | 0 | 10 | 110 | 8015.308 | 0.960 | 27.279 |
| C2 | 120 | 22 | 1 | 50 | 1 | 1 | 1 | 0 | 8084.517 | 0.936 | 1.563 |
| C3 | 105 | 7 | 13 | 44 | 0 | 0 | 10 | 100 | 7879.143 | 0.919 | 4.821 |
| C4 | 120 | 9 | 19 | 37 | 0 | 1 | 18 | 95 | 7965.592 | 0.931 | 5.743 |

The last three columns restrict requests to turns 1–40, retaining early stops. The original trials ran to declaration or 65 turns. Their reported outcomes are unchanged. A shorter horizon, different serving load, the 2,048-token C1 ceiling and the single-user prompt layout all changed relative to the historical baseline. Their effects cannot be separated from image compression in this comparison. These three seeds are descriptive and do not establish a success-rate improvement.

C4 selected the 384-token allowance on 101/120 turns (84.2%). Those turns consumed 95.9% of C4 inference time. The near-range rule fired 86 times, prior errors 55 times, gripper changes 49 times, stalls 4 times and first turns 3 times. Several triggers could apply on one turn.

| C4 branch | Turns | Mean reasoning | Mean TTFT s | Mean inference s | Mean wall s | No-ops | Errors |
| --- | --- | --- | --- | --- | --- | --- | --- |
| critical | 101 | 377.178 | 0.946 | 6.542 | 12.889 | 9 | 55 |
| routine | 19 | 0 | 0.854 | 1.498 | 7.656 | 0 | 2 |

## What limits the episode budget

At 40 turns the 120 s target allows 3.00 s per turn, or 1.50 s for 60 s. Even a 22-turn episode like the reference success allows only 5.45 s or 2.73 s. The non-thinking condition averaged 1.56 s of inference plus 7.60 s outside inference per turn. Its movement commands without execution errors took 8.98 s per turn including inference. Across the 12 launches, setup and final scoring added 40.2 s per episode on average. 12/12 runs exceeded 120 s outside inference alone.

Over turns 1–40, C1 averaged 8,015 prompt tokens versus 77,573 for continuous history, and TTFT averaged 0.96 versus 2.02 s. But C1 hit its reasoning ceiling on 91.7% of requests and averaged 26.32 s decoding. C3 averaged 3.90 s decoding and C4 averaged 4.81 s. C4 marked 4 stall-recovery requests, consuming 26.5 s of inference.

11/12 trials reached 40 turns. C3 seed 42 made the only early declaration at turn 25. It failed both lift and placement checks. Across all new trials, 71 no-ops consumed 1208.1 s (15.2% of episode time). Error turns consumed 3742.9 s (47.0%). These overlapping categories are diagnostic, and some stationary commands may be legitimate holds.

Joint tracking or limit errors accounted for 161 of 209 error turns. Their mean non-inference time was 11.18 s. Of 45 unparseable replies, 39 hit the output length limit. The five-mode smoke test overestimated live format reliability. The server reported 0 cached prefix tokens out of 3,715,160 prompt tokens in scored requests. This statistic excludes separate multimodal encoder cache hits.

## Three tests for Wave 2

1. **Reduce rendering during transit.** World steps with rendering cost 3.92 s per turn across all new runs, compared with 14.3 ms of JPEG and base64 work. Test the camera and video change from the replay in paired closed-loop trials. Check the brightness change in the opposite view and try a short render warm-up before capture. Keep physics substeps, control updates and contact sampling fixed. Require preserved placement and report worst-case time including and excluding startup.

2. **Spend reasoning on transitions.** Compare C4 with a policy that triggers only on entry into the near range, the first measured gripper change after closing or a new error. Test xhigh capped at 512 tokens on those transitions and off or low-64 otherwise. Enforce a cooldown until the observed phase changes. A signed near-zero depth can persist during a hold. Track high-budget share, qualifying lift, sustained carry and terminal release on the same seeds.

3. **Test recovery and compact history separately.** First constrain the output to the official pipe grammar and test explicit error recovery using only the previous command, Z and opening changes, and the error flag. Measure malformed replies, repeated joint failures and placement. Then keep the task instructions first, restore the latest user/assistant exchange, and bound older text with an observable state summary. Compare TTFT, real cache hits, time to lift and place rate. Preserve native current views and all model decisions.

## Protocol and reproducibility

All trials used the original fixed banana and white plate, 32° front view and replace_wrist order (external, annotated wrist, opposite). Native JPEG Q90 was retained. Each step included the previous and current observation plus a structured pre-action log of all previous steps, signed TCP-Z readings for both half-axes, measured opening, requested action and execution status. Malformed actions are logged as INVALID. The policy never receives evaluation, contacts, object poses, goal coordinates or a privileged overlay.

Seeds were 42, 1042 and 2042, incremented by one per turn. Temperature was 1.0, top-p 0.95 and top-k 20. C1 used xhigh with a 2,048-token thinking ceiling, C2 disabled thinking, C3 used low with 256 tokens and C4 used low with 384 tokens only on critical turns. Each mode reserved 128 output tokens beyond its thinking ceiling. C4 triggers on turn 1, either available signed Z reading ≤5 cm, an absolute measured opening change ≥0.05, a prior execution error or two consecutive stationary commands with equal gripper requests.

The official loop stops on model declaration or turn 40. The reference scorer requires a sample with more than 1 cm lift and both contact forces above 0.1 N, plus terminal inside-target, on-target-height, released and speed below 0.02 m/s. Recorded telemetry and terminal results were rescored independently. The native scene success flag was never used as an early stop.

The live vLLM service uses gittensor-model-hub/Qwen3.8-27B-NVFP4-RTX5090 on GPU 6, flashinfer_cutlass, FP8 KV, a 32,768-token window and prefix caching. Health and model identity were checked at 2026-12-16T03:20:20+00:00.  See `server.json` for reuse. The server logged default FP8 scaling factors, a possible accuracy limitation shared with this serving setup.

The script directory is `experiments/banana_speed/`. Source hashes and run order are in `protocol.json`. From the repository root, `./python.sh experiments/banana_speed/test_policy.py` checks the policies and `./python.sh experiments/banana_speed/report.py` validates the completed trial data and regenerates this report with the server running. The two-level `wave1_summary.csv` has trial and condition rows, with condition outcomes encoded as fractions. The request-level file is `wave1_requests.csv`. Supporting measurements are in `diagnostics.csv`, `smoke.jsonl` and `profile_steps.csv`. The initial offline smoke script skipped a required previous frame and stopped. Only its corrected, complete rerun is included. No scored trial required a retry.
