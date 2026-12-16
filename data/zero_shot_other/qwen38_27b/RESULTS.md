# 阿里云 Qwen3.8-27B 抓取放盘基线

更新于 2026-12-11 02:47 UTC。已评分 1/9 局。

| 物体 | 已评分 | 成功率 | 平均墙钟（分钟/局） | 平均 API 等待（分钟/局） |
| --- | ---: | ---: | ---: | ---: |
| banana | 0/3 | — | — | — |
| cucumber | 1/3 | 1/1（100.0%） | 12.6 | 9.0 |
| carrot | 0/3 | — | — | — |
| 合计 | 1/9 | 1/1（100.0%） | 12.6 | 9.0 |

| 物体 | 局次 | 状态 | 已评估步数 | 单局墙钟（分钟） | API 等待（分钟） |
| --- | ---: | --- | ---: | ---: | ---: |
| banana | 1 | 中断 (`banana/trial_01/attempt_02/`) | 16 | 15.2 | 10.9 |
| banana | 2 | 中断 (`banana/trial_02/attempt_01/`) | 0 | 2.6 | 0.0 |
| banana | 3 | 待运行 | 0 | — | — |
| cucumber | 1 | 成功 (`cucumber/trial_01/attempt_02/`) | 21 | 12.6 | 9.0 |
| cucumber | 2 | 待运行 | 0 | — | — |
| cucumber | 3 | 待运行 | 0 | — | — |
| carrot | 1 | 中断 (`carrot/trial_01/attempt_02/`) | 22 | 15.2 | 11.0 |
| carrot | 2 | 待运行 | 0 | — | — |
| carrot | 3 | 待运行 | 0 | — | — |

测试已按要求暂停。黄瓜第 1 局通过物理评分，香蕉和胡萝卜的中断局没有计入成功率。

## 已有请求耗时对比

[耗时排查、官方参考与优化取舍](LATENCY.md)

下表统计客户端有完整计时的在线模型请求，单位为秒。百炼计时截止到流式响应结束。OpenRouter 的计时包括有记录的空回答，按请求 ID 去重，不计回放或未写入用量文件的 HTTP 错误。不同服务的输出预算、思考档位和图像历史会影响比较。

| 服务和模型 | 请求数 | 中位数 | 平均 | P95 | 最长 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 本次百炼 Qwen3.8-27B，三种物体 | 59 | 11.2 | 31.4 | 129.4 | 293.8 |
| 历史 OpenRouter Qwen3.8-27B，香蕉 | 4 | 23.0 | 24.6 | 34.1 | 35.3 |
| 历史 OpenRouter Nemotron 3.5 Super VL 免费路由，香蕉 | 98 | 24.0 | 29.1 | 69.6 | 120.3 |

本次 8/59 个请求用时超过 60 秒，占累计 API 等待的 66.5%。59 个已完成请求的客户端记录均为一次 HTTP 尝试。最慢的是胡萝卜第 18 步，输入 59,699 个 token、输出 399 个 token，共 293.8 秒。日志只有请求总耗时，无法进一步定位服务端排队、长输入处理或传输各占多少。本次逐局数据 (`trials.csv`) · 胡萝卜 API 记录 (`carrot/trial_01/attempt_02/api_usage.json`)

同模型、同物体的香蕉首步，百炼用 117.3 秒返回可执行动作。OpenRouter 前两次用尽预算，第三次返回的文本仍因夹爪格式错误而无法执行，首步累计 71.3 秒。第 2 步分别耗时 4.4 秒和 27.3 秒。OpenRouter 得到首个可执行动作前，累计 API 等待 98.5 秒。OpenRouter 在第 3 步因 HTTP 402 中断。Nemotron 的 98 个请求跨五种运行配置，使用 first-recent 历史模式；其中 unguided 的成功局有 43 个动作回复、44 个计时请求，整局 25 分 44 秒。本次黄瓜的成功局有 21 个动作回复，整局 12 分 37 秒，API 等待 8 分 57 秒。OpenRouter 同模型日志 (`../../qwen@qwen3.8-27b/pick_place_banana/baseline/run.log`) · 历史汇总 (`../../../easg-model-comparison.csv`)

历史 Gemma 4 31B 首步接口重试耗尽，未记录可用的单请求耗时。

## 测试口径

每种物体各运行三局，每局重新启动 Isaac Sim 5.1，使用默认固定位置、白盘、原版提示词和完整图像对话历史。最多 65 个动作回合，沿用官方逐步物理评分和停止条件。抬升超过 5 cm、抬起时有双指接触、物体落在盘内及盘面高度、夹爪释放、终速低于 2 cm/s 时判成功。每个物体分母只有三局。[EASG 上游说明](https://github.com/General-Robo/EASG/blob/ca10d8f9a08ceea1b8e6d6838391bb2d711544e1/README.md#pick-and-place)

场景、动作、评分器和提示词取自官方提交 `ca10d8f`，快照保存在 `protocol/`。推理直连百炼北京 `qwen3.8-27b`，使用流式返回、温度 0、`reasoning_effort=xhigh`、`max_tokens=4096` 和原分辨率 JPEG Q90。两个服务的思考与输出预算语义可能不同。[百炼模型说明](https://help.aliyun.com/zh/model-studio/qwen3-8-27b) · [百炼接口参数](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions/)

单局墙钟从启动仿真进程计至退出，包含建场、渲染、模型调用、执行和落盘；API 等待累计实际模型请求时间，包含请求重试。未完成的进程单列，只有物理成功或完整执行 65 步才进入正式分母。启动预检与独立的接口连通性检查均排除在正式局耗时外。

官方 README 报告约 55%，没有给出样本量或三个物体的分项统计。启动预估以三路并行、20 步/局和 3–6 分钟/步计算，约 3–6 小时。每个已评分目录含录像 `execution.mp4`、物理评分 `result.json`、调用时间 `api_usage.json` 和逐步观察/动作，便于后续对照。

逐局 CSV (`trials.csv`)


> Paths displayed as code refer to the original experiment directory. The archive contains selected artifacts.
