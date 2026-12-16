# 外部原图与修正 TCP 坐标轴腕图

与同为全局 batch 128、70 epoch 的三图组配对。两组使用同一 Qwen3.5-0.8B 底座、动作标签、演示、LoRA 配方、随机种子和最终更新数。双图组使用 8 张 A800，每卡 8 个样本、梯度累积两次；三图组使用 16 张 A800，每卡 8 个样本、无梯度累积。设备分片和随机数轨迹可能不同。

训练端、LIBERO 和 Isaac 的策略输入顺序均为外部 RGB、画有修正 TCP 三轴的腕部 RGB，每张均为 128×128。与上一组相比，移除原始腕图槽位及相应的一句提示。在三个入口各取一个匹配观测逐像素核对，两张保留图的像素都与三图组相同。训练处理器输出 (`verification/training-input.json`) · 逐像素对照 (`verification/matched_three_image_pixels.json`)

- 抽屉训练数据与动作偏好审计 (`audit/DRAWER_AUDIT.md`)
- A800 训练进度与完工时间估计 (`training-progress.json`)
- 闭环评测状态 (`status.json`)
- 训练启动命令 (`protocol/cluster/node.sh`) · 评测配置 (`protocol/eval_contract.json`)

最终 step 34,090 回传且校验通过后，本机运行 LIBERO-Spatial 的 480 局（3 个种子 × 10 项任务 × 16 个初态，上限 600 步）和 Isaac 的 8 项任务（每项一次，上限实际 480 秒）。评分完成后生成 RESULTS.md、逐局配对 CSV 及训练和推理动作分布对照。保留 Isaac 八个任务的视频，LIBERO 预先选定种子 7、初态 0 的十个任务视频。


> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
