# 代表性视频索引（共 19 条，202 MB）

每条视频均对应 [REPORT.md](../REPORT.md) 中的核心复现发现。

## 1. Qwen3.5-397B-A17B 官方模板零样本（`zero_shot_397b/`，11 条）

| 文件 | 任务 | 结果 | 步数 / 终止 | 说明（对应源路径） |
|---|---|---|---|---|
| [1.1.1_cucumber_SUCCESS_15t.mp4](zero_shot_397b/1.1.1_cucumber_SUCCESS_15t.mp4) | 1.1.1 抓黄瓜 | 成功 | 15 / `model_declared_done` | 典型成功抓取（`round_1/1.1.1/trial_03/attempt_009`） |
| [1.1.1_cucumber_FAIL_false_done_11t.mp4](zero_shot_397b/1.1.1_cucumber_FAIL_false_done_11t.mp4) | 1.1.1 抓黄瓜 | 失败 | 11 / `model_declared_done` | **假阳性完成幻觉**：未接触黄瓜即报完成（`round_1/1.1.1/trial_06/attempt_001`） |
| [1.1.2_block_SUCCESS_19t.mp4](zero_shot_397b/1.1.2_block_SUCCESS_19t.mp4) | 1.1.2 拾方块 | 成功 | 19 / `model_declared_done` | 典型成功拾起（`round_1/1.1.2/trial_08/attempt_001`） |
| [1.1.2_block_FAIL_drop_false_done_22t.mp4](zero_shot_397b/1.1.2_block_FAIL_drop_false_done_22t.mp4) | 1.1.2 拾方块 | 失败 | 22 / `model_declared_done` | 曾抬起但滑脱，模型未察觉仍报完成（`round_1/1.1.2/trial_04/attempt_008`） |
| [1.1.3_banana_SUCCESS_15t.mp4](zero_shot_397b/1.1.3_banana_SUCCESS_15t.mp4) | 1.1.3 香蕉放盘 | 成功 | 15 / `model_declared_done` | 4/30 成功案例之一（`round_1/1.1.3/trial_04/attempt_010`） |
| [1.1.3_banana_FAIL_thinking_cutoff_54t.mp4](zero_shot_397b/1.1.3_banana_FAIL_thinking_cutoff_54t.mp4) | 1.1.3 香蕉放盘 | 失败 | 54 / `model_no_final_action` | **多阶段失灵 + 思考预算耗尽**：抬起后长程纠错至 54 步思考截断（`round_1/1.1.3/trial_08/attempt_005`） |
| [1.2.1_laptop_SUCCESS_7t.mp4](zero_shot_397b/1.2.1_laptop_SUCCESS_7t.mp4) | 1.2.1 合笔记本 | 成功 | 7 / `model_declared_done` | 高容错向下按压，7 步干净完成（`round_3/1.2.1/trial_06/attempt_001`） |
| [1.2.1_laptop_FAIL_incomplete_7t.mp4](zero_shot_397b/1.2.1_laptop_FAIL_incomplete_7t.mp4) | 1.2.1 合笔记本 | 失败 | 7 / `model_declared_done` | 未完全闭合即报完成（`round_1/1.2.1/trial_10/attempt_003`） |
| [1.2.2_drawer_SUCCESS_only1of30_39t.mp4](zero_shot_397b/1.2.2_drawer_SUCCESS_only1of30_39t.mp4) | 1.2.2 推抽屉 | 成功 | 39 / `model_declared_done` | **全场唯一 1/30 成功**，过程伴随 29 次执行报错（`round_2/1.2.2/trial_06/attempt_001`） |
| [1.2.2_drawer_FAIL_ik_errors_30t.mp4](zero_shot_397b/1.2.2_drawer_FAIL_ik_errors_30t.mp4) | 1.2.2 推抽屉 | 失败 | 30 / `model_declared_done` | **运动学/IK 脱节典型**：25 次执行报错后误报完成（`round_1/1.2.2/trial_01/attempt_009`） |
| [1.3_towel_FAIL_false_done_11t.mp4](zero_shot_397b/1.3_towel_FAIL_false_done_11t.mp4) | 1.3 折毛巾 | 失败 | 11 / `model_declared_done` | 0/30 典型失败：几乎未折叠即自判完成（`round_1/1.3/trial_02/attempt_003`） |

## 2. 前沿闭源 VLM 对照：GPT-6.2-Sol（`zero_shot_gpt62/`，2 条）

| 文件 | 任务 | 结果 | 步数 / 单步均时 | 说明 |
|---|---|---|---|---|
| [pick_place_banana_SUCCESS_19t.mp4](zero_shot_gpt62/pick_place_banana_SUCCESS_19t.mp4) | 普通香蕉入盘 | 成功 | 19 / 4.0 s | 100% 顶点入盘，推理速度比 397B 快 ~50 倍 |
| [occluded_banana_place_SUCCESS_30t.mp4](zero_shot_gpt62/occluded_banana_place_SUCCESS_30t.mp4) | 遮挡香蕉入盘 | 成功 | 30 / 2.9 s | 97.1% 顶点入盘，展示强闭源 VLM 的零样本上限 |

## 3. LIBERO 微调与跨仿真因果诊断（`libero_and_diagnosis/`，6 条）

| 文件 | 模型 / 场景 | 结果 | 核心证明点 |
|---|---|---|---|
| [tcp136220_isaac_close_drawer_SUCCESS_artifact.mp4](libero_and_diagnosis/tcp136220_isaac_close_drawer_SUCCESS_artifact.mp4) | Qwen3.5-0.8B TCP 136220 → Isaac 抽屉 | “成功”（1/8） | 27 步中 20 步关节报错，靠盲目下压撞关滑轨 |
| [diagnosis_failed_banana_replay_closes_drawer.mp4](libero_and_diagnosis/diagnosis_failed_banana_replay_closes_drawer.mp4) | **因果对照：失败香蕉动作回放 → 抽屉** | **“通过”** | **杀手级证据**：完全不看抽屉、全程开爪，仅回放失败香蕉轨迹前 12 步照样把抽屉撞关到 0.00 cm |
| [diagnosis_grasp_handoff_drops_banana.mp4](libero_and_diagnosis/diagnosis_grasp_handoff_drops_banana.mp4) | **因果对照：已抓起香蕉交接给 TCP 模型** | **失败** | **杀手级证据**：几何脚本已抓稳抬高 9.98 cm 交接，模型第 2 步即张爪丢弃香蕉 |
| [tcp_compass3_isaac_close_drawer_collapse.mp4](libero_and_diagnosis/tcp_compass3_isaac_close_drawer_collapse.mp4) | A800 三图修正轴 TCP → Isaac 抽屉 | “成功”（1/8） | 99.3% 指令坍缩至 `+Y/+Z`、89.9% 全开爪的动作坍缩撞关案例 |
| [libero_spatial_task00_SUCCESS.mp4](libero_and_diagnosis/libero_spatial_task00_SUCCESS.mp4) | A800 双图 TCP → LIBERO-Spatial Task 0 | 成功 | 域内正常闭环抓碗放盘（`seed_7/task_00/state_000`） |
| [libero_spatial_task01_FAIL.mp4](libero_and_diagnosis/libero_spatial_task01_FAIL.mp4) | A800 双图 TCP → LIBERO-Spatial Task 1 | 失败 | 域内典型失败对照（`seed_7/task_01/state_000`） |
