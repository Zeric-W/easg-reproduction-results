# C 组三图 TCP 的 A800 训练与评测

目标查看时间为北京时间 2026 年 12 月 9 日 10:00。此目录对应从 Qwen3.5-0.8B 基座开始的独立运行。切换前的四卡训练保存在相邻目录。三图协议、修正 TCP 四字段动作、62,250 个样本、LoRA r=16、损失权重、学习率 5e-5、4% warmup、cosine 调度与种子 42 沿用上一轮配置。

| 项目 | 此次运行 |
|---|---|
| 训练设备 | 两台各 8 张 NVIDIA A800-SXM4-80GB，共 16 张 |
| 批量 | 每卡 8、累积 1 次，全局 128 |
| 训练量 | 70 个完整 epoch，每个 epoch 487 次更新，共 34,090 步 |
| 计算配置 | BF16，SDPA，关闭梯度检查点以减少反向重算 |
| 正式 LIBERO | 10 个任务 × 16 个初态 × 3 个种子，最多 600 步，共 480 局 |
| 正式 Isaac | 8 个任务各 1 局，每局实际用时上限 480 秒，含仿真器启动 |

## 查看当前进度与结果

- 训练实时进度 (`training-progress.json`) 由主训练节点同步，含最近步数、epoch、loss、已落盘 checkpoint。在获得跨两次采样的进展后，另列实测吞吐与训练结束预估。正式评测耗时另计。
- 正式评测状态 (`status.json`) 记录权重到达本机与 480 + 8 局闭环的阶段。所有回合完成后，正式结果写入 `RESULTS.md`，逐局对照见 `paired_tcp_episodes.csv`。
- 闭环评测使用跑满 70 个 epoch 的最终权重。启动后第 30 至 304 步的 274 次更新实耗 119 秒，包含一次 checkpoint 保存。按此速度预计北京时间 12 月 8 日 21:22 训练结束，22:37–23:22 完成正式评测。滚动预计时间见训练实时进度。首次实测速率 (`verification/throughput-forecast.json`)
- 训练启动参数 (`protocol/cluster/node.sh`) · 双机训练及恢复入口 (`protocol/cluster/cluster.py`) · 评测口径 (`protocol/eval_contract.json`)

历史双图 TCP 同样训练 70 个 epoch，全局 batch 32，共 136,220 步。因此本次可以在同等样本遍历次数下比较整体表现。结果差异同时包含三图输入和训练批量的影响。


> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
