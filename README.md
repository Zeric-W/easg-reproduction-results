# EASG 复现实验结果

这里汇总了我们对 [VLMs are Native Action Models](https://arxiv.org/abs/2610.12832v1) 的三组实验。报告、逐局计分、对照图和 19 条代表性视频存放在本仓库。训练、评测和场景实现见配套的 [EASG 代码库](https://github.com/Zeric-W/easg-reproduction)。

[论文与实测对照](CLAIM_VS_REPRO.md) · [复现报告](REPORT.md) · [香蕉放盘速度实验](SPEED_RESULTS.md) · [视频索引](videos/INDEX.md) · [数据校验](#数据校验)

## 主要发现

| 问题 | 实测观察 | 核对数据 |
|---|---|---|
| 大模型零样本操作的成功率有多高？ | Qwen3.5-397B-A17B 在 Isaac Sim 六项任务中成功 **47/180（26.1%）**。合笔记本成功 25/30，折毛巾 0/30。 | [180 局计分表](data/zero_shot_397b/trials.csv) · [协议](data/zero_shot_397b/protocol.json) |
| 论文描述和开源微调实现有什么差异？ | 论文以夹爪坐标系描述方向和幅值。随库转换脚本使用基座坐标系下的位移、旋转向量和夹爪值。相同 136,220 步训练后，基座组为 **382/480**，夹爪组为 **367/480**。 | [动作实例](CLAIM_VS_REPRO.md) · [配对评测](data/libero_finetune/tcp_vs_frame_136220/README.md) |
| 官方权重能否复测到接近论文的水平？ | 官方 Spatial LoRA 在 LIBERO-Spatial 成功 **439/480（91.46%）**，与论文报告的 92.5% 相差 1.04 个百分点。 | [三种子复测](data/libero_finetune/official_480/README.md) |
| 香蕉放盘能否在两分钟内完成？ | **54 局中没有在两分钟内成功的记录**。第四轮 W4_C 成功 2/3，最快 138.94 秒。第五轮四次有效抓起，零次放盘。 | [逐局耗时](SPEED_RESULTS.md) · [54 局数据](speed_study_20261216/wave5/all_trials.csv) |

**比较边界**　六任务零样本评测使用 Isaac Sim、Franka 和 397B 模型，论文中的真机数字来自不同的机器人和模型。两组数据之间的差值不能单独归因于方法。训练对照与官方 LoRA 复测也要分开解读。逐局总表中已经收录的官方 480 局不应重复计数。

## 从一次失败看评测标准

在同一抽屉布局中，[回放一次失败的抓香蕉动作](videos/libero_and_diagnosis/diagnosis_failed_banana_replay_closes_drawer.mp4) 也能触发关抽屉成功。这个反例说明，单看终局分数很难区分模型是否理解了指令。可以结合 [动作回放、换图和换指令对照](data/libero_finetune/isaac_diagnosis_20261209/RESULTS.md) 查看证据。

## 速度实验

![相同种子下的香蕉放盘耗时与物理判定](figures/banana_wall_time.png)

**第五轮的主要发现**　把允许步幅从 6 cm 放宽至 10 cm 后，超过 6 cm 的六个动作全部发生在持物候选回合之外。单纯加大上限没有让模型在持物时迈出更长的一步。[第五轮报告](speed_study_20261216/WAVE5_REPORT.md) · [18 组对照](speed_study_20261216/wave5/master_pareto.csv) · [234 次请求](speed_study_20261216/wave5/requests.csv)

[前三轮提速报告](SPEED_STUDY.md) 记录了分辨率、视觉历史和思考预算的变化。[后续对照](SPEED_RESULTS.md) 按相同种子拆开推理和仿真耗时。每种策略只有三局，结果用于筛选下轮实验，不能据此认定稳定成功率。

## 数据校验

在仓库根目录运行以下命令。校验脚本只依赖 Python 3 标准库。

```bash
python3 verify_results.py
sha256sum -c SHA256SUMS
```

- [复现代码](https://github.com/Zeric-W/easg-reproduction) 包含训练与仿真评测实现。[代码库阶段快照](https://github.com/Zeric-W/easg-reproduction/tree/55a08241d560a0c74e8751f8f759240618609f33) 记录了较早的迁移实验。速度实验另有本地修改，各轮协议中的源码摘要用于核对实际版本。
- [上游提交](https://github.com/General-Robo/EASG/tree/ca10d8f9a08ceea1b8e6d6838391bb2d711544e1) 对应本次复现采用的开源基线。论文和第三方源码通过原始链接提供。视频为仿真评测片段。
- 本仓库保留计分、耗时、协议和必要的诊断记录。完整模型权重、逐帧图像、全量遥测、内部地址和服务凭据不随结果发布。历史报告中以行内代码标出的运行目录路径仅供追溯。
