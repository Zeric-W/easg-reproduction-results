# C 组三图 TCP 闭环评测

最终权重 step 34090，SHA-256 `91444785b132a33e7eefe6d1ac57143cd8ef867b1f94950443042b9925aabf58`。

LIBERO-Spatial 共 269/480 成功，成功率 56.0%。

| 种子 | 成功 / 总数 |
|---|---|
| 7 | 92 / 160 |
| 107 | 92 / 160 |
| 207 | 85 / 160 |

| LIBERO 任务 ID | 成功 / 总数 |
|---|---|
| 0 | 31 / 48 |
| 1 | 14 / 48 |
| 2 | 41 / 48 |
| 3 | 32 / 48 |
| 4 | 19 / 48 |
| 5 | 31 / 48 |
| 6 | 21 / 48 |
| 7 | 31 / 48 |
| 8 | 35 / 48 |
| 9 | 14 / 48 |

Isaac 共 1/8 成功，每个任务一次。

| Isaac 任务（点击播放录像） | 成功 | 实际用时（秒） | 仿真用时（秒） | 结束原因 |
|---|---|---:|---:|---|
| pick_place_banana (`isaac/pick_place_banana/execution.mp4`) | False | 480.0 | 127.9 | wall_time_limit |
| occluded_banana_switch_book (`isaac/occluded_banana_switch_book/execution.mp4`) | False | 480.0 | 89.0 | wall_time_limit |
| occluded_banana_place (`isaac/occluded_banana_place/execution.mp4`) | False | 480.0 | 98.7 | wall_time_limit |
| close_drawer (`isaac/close_drawer/execution.mp4`) | True | 288.0 | 75.8 | success |
| occluded_banana_switch_book_side_hint (`isaac/occluded_banana_switch_book_side_hint/execution.mp4`) | False | 480.0 | 49.6 | wall_time_limit |
| close_laptop (`isaac/close_laptop/execution.mp4`) | False | 480.0 | 172.3 | wall_time_limit |
| grasp_cube (`isaac/grasp_cube/execution.mp4`) | False | 480.0 | 34.6 | wall_time_limit |
| grasp_cucumber (`isaac/grasp_cucumber/execution.mp4`) | False | 480.0 | 81.0 | wall_time_limit |

## 与上轮同为 70 个 epoch 的双图 TCP 对照

LIBERO 相同种子、任务和初态下，双图和三图均成功 224 局，仅双图成功 143 局，仅三图成功 45 局，均失败 68 局。成功率变化 -20.42 个百分点。

Isaac 历史双图 1/8，本轮三图 1/8。每个任务各测一次。三图方案同时引入坐标标记、第三个图像槽位及对应的提示文字，差值衡量整套方案的效果。
两组均完整训练 70 个 epoch。本轮全局 batch 128，共 34,090 次更新；历史双图全局 batch 32，共 136,220 次更新。图像和训练批量同时变化，差值包含两者影响。

## LIBERO 计分回合的三图输入核查

训练和 LIBERO 评测的图像顺序均为外部原图、带修正 TCP 坐标轴的腕图、原始腕图，每张 128×128。用各步的实际提示和模型处理器重算输入长度，全部 480 局、145,483 次服务端返回的输入 token 数都与三图吻合，匹配双图的次数为 0。种子 7、任务 0、初态 0 第一步服务端记录 674 个 token；保留相同提示并移除第三张图时为 608 个。逐步统计验证图像数量，图像内容与顺序由冻结的评测代码和保存的输入样本核查。

逐步核查汇总 (`verification/libero_image_slots_audit.json`) · 训练处理器记录 (`verification/training-input.json`) · LIBERO 输入样本 (`verification/libero-input/check.json`)


> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
