# 外部原图＋修正坐标轴腕图闭环评测

最终权重 step 34090，SHA-256 `275451509471fe678c0f73a61994aff4172f5e30381ebe4d38351d34cb9046c3`。

LIBERO-Spatial 共 330/480 成功，成功率 68.8%。

| 种子 | 成功 / 总数 |
|---|---|
| 7 | 105 / 160 |
| 107 | 111 / 160 |
| 207 | 114 / 160 |

| LIBERO 任务 ID | 成功 / 总数 |
|---|---|
| 0 | 41 / 48 |
| 1 | 34 / 48 |
| 2 | 43 / 48 |
| 3 | 43 / 48 |
| 4 | 30 / 48 |
| 5 | 36 / 48 |
| 6 | 35 / 48 |
| 7 | 8 / 48 |
| 8 | 41 / 48 |
| 9 | 19 / 48 |

Isaac 共 0/8 成功，每个任务一次。

| Isaac 任务 | 成功 | 实际用时（秒） | 仿真用时（秒） | 结束原因 |
|---|---|---:|---:|---|
| pick_place_banana | False | 480.0 | 98.6 | wall_time_limit |
| occluded_banana_switch_book | False | 480.0 | 118.7 | wall_time_limit |
| occluded_banana_place | False | 480.0 | 138.9 | wall_time_limit |
| close_drawer | False | 480.0 | 64.8 | wall_time_limit |
| occluded_banana_switch_book_side_hint | False | 480.0 | 140.4 | wall_time_limit |
| close_laptop | False | 480.0 | 164.7 | wall_time_limit |
| grasp_cube | False | 480.1 | 140.0 | wall_time_limit |
| grasp_cucumber | False | 480.0 | 141.9 | wall_time_limit |

## 与同批量三图实验的配对对照

两组均为 70 epoch、全局 batch 128、34,090 次更新。双图组采用 8 张 A800、梯度累积 2，三图组采用 16 张 A800、梯度累积 1。
480 局中两组均成功 203 局，仅双图成功 127 局，仅三图成功 66 局，均失败 84 局。双图减三图为 +12.71 个百分点。
Isaac 双图 0/8，三图 1/8，每种设置每任务仅 1 局。

## 视频

- pick_place_banana (`isaac/pick_place_banana/execution.mp4`)
- occluded_banana_switch_book (`isaac/occluded_banana_switch_book/execution.mp4`)
- occluded_banana_place (`isaac/occluded_banana_place/execution.mp4`)
- close_drawer (`isaac/close_drawer/execution.mp4`)
- occluded_banana_switch_book_side_hint (`isaac/occluded_banana_switch_book_side_hint/execution.mp4`)
- close_laptop (`isaac/close_laptop/execution.mp4`)
- grasp_cube (`isaac/grasp_cube/execution.mp4`)
- grasp_cucumber (`isaac/grasp_cucumber/execution.mp4`)
- LIBERO task_00_pick_up_the_black_bowl_between_the_plate_and_the_ramekin_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_00_pick_up_the_black_bowl_between_the_plate_and_the_ramekin_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_01_pick_up_the_black_bowl_next_to_the_ramekin_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_01_pick_up_the_black_bowl_next_to_the_ramekin_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_02_pick_up_the_black_bowl_from_table_center_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_02_pick_up_the_black_bowl_from_table_center_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_03_pick_up_the_black_bowl_on_the_cookie_box_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_03_pick_up_the_black_bowl_on_the_cookie_box_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_04_pick_up_the_black_bowl_in_the_top_drawer_of_the_wooden_cabinet_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_04_pick_up_the_black_bowl_in_the_top_drawer_of_the_wooden_cabinet_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_05_pick_up_the_black_bowl_on_the_ramekin_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_05_pick_up_the_black_bowl_on_the_ramekin_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_06_pick_up_the_black_bowl_next_to_the_cookie_box_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_06_pick_up_the_black_bowl_next_to_the_cookie_box_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_07_pick_up_the_black_bowl_on_the_stove_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_07_pick_up_the_black_bowl_on_the_stove_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_08_pick_up_the_black_bowl_next_to_the_plate_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_08_pick_up_the_black_bowl_next_to_the_plate_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)
- LIBERO task_09_pick_up_the_black_bowl_on_the_wooden_cabinet_and_place_it_on_the_plate (`seeds/seed_7/libero_spatial/task_09_pick_up_the_black_bowl_on_the_wooden_cabinet_and_place_it_on_the_plate/rollout_000_state_000/rollout.mp4`)

## 动作方向与夹爪偏好

按全部模型输出计数，每张表中的一次预测计一票。TCP 主轴取平移绝对分量最大的唯一轴。

| 来源 | 预测数 | TCP +Y 或 +Z 占主导 | 要求完全开爪 |
|---|---:|---:|---:|
| 三图 LIBERO | 145,483 | 53.91% | 49.36% |
| 双图 LIBERO | 122,134 | 55.44% | 53.77% |
| 三图 Isaac | 916 | 99.34% | 89.85% |
| 双图 Isaac | 742 | 91.37% | 87.06% |

训练数据与上一轮关抽屉案例核查 (`audit/DRAWER_AUDIT.md`)。



> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
