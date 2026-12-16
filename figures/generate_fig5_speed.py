import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 180
plt.rcParams["savefig.dpi"] = 180

OUT = Path(__file__).resolve().parent
DATA = OUT.parent / "speed_study_20261216/wave3/master_pareto.csv"

rows = list(csv.DictReader(DATA.open()))

SHORT = {
    "front32_continuous": "基线 front32\n(连续全图 xhigh)",
    "C1_mem_recent1_xhigh": "W1-C1\n滑窗+xhigh",
    "C2_mem_recent1_nothink": "W1-C2\n滑窗+关思考",
    "C3_mem_recent1_low256": "W1-C3\n滑窗+low256",
    "C4_adaptive_v1": "W1-C4\n滑窗+自适应v1",
    "W2_A_lowres640_multiturn_low": "W2-A\n640多轮+low512",
    "W2_B_anchor_text_multiturn_low": "W2-B\n锚点纯文+low512",
    "W2_C_lowres640_adaptive_edge": "W2-C\n640+边沿自适应",
    "W2_D_lowres640_adaptive_turbo": "W2-D\n640+极速Turbo",
    "W3_A_low512_holdfix": "W3-A\n640+hold修复",
    "W3_B_prefixsafe_med_adaptive": "W3-B\n640+无损自适应",
    "W3_C_res512_prefixsafe_adaptive": "W3-C\n512+无损自适应",
}

C_DARK = "#1E293B"
C_INF = "#2563EB"
C_SIM = "#F59E0B"
C_RED = "#DC2626"
C_GREEN = "#16A34A"

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16.0, 6.8), gridspec_kw={"width_ratios": [1.45, 1.0]})
fig.patch.set_facecolor("white")

# Left panel: Horizontal stacked bar of Mean Wall Time (Inference + Sim) + Worst marker + Lift/Place badges
y = np.arange(len(rows))[::-1]
inf_s = np.array([float(r["inference_s"]) for r in rows])
sim_s = np.array([float(r["sim_wall_s"]) for r in rows])
wall_s = np.array([float(r["mean_wall_s"]) for r in rows])
worst_s = np.array([float(r["worst_wall_s"]) for r in rows])
lifts = [int(r["lift"]) for r in rows]
places = [int(r["place"]) for r in rows]
labels = [SHORT[r["condition"]] for r in rows]

h = 0.62
ax1.barh(y, inf_s, h, color=C_INF, alpha=0.88, label="平均纯推理耗时 (s)")
ax1.barh(y, sim_s, h, left=inf_s, color=C_SIM, alpha=0.88, label="平均仿真/非推理耗时 (s)")
ax1.scatter(worst_s, y, color=C_RED, marker="D", s=34, zorder=6, label="最差单局墙钟 (s)")
ax1.axvline(120.0, color=C_GREEN, linestyle="--", lw=2.0, zorder=5, label="目标红线：120 s (2分钟)")

# Wave separator bands
ax1.axhline(10.5, color="#CBD5E1", lw=1.0, ls=":")
ax1.axhline(6.5, color="#CBD5E1", lw=1.0, ls=":")
ax1.axhline(2.5, color="#CBD5E1", lw=1.0, ls=":")

for i in range(len(rows)):
    x_txt = max(wall_s[i], worst_s[i]) + 22
    tag = f"{wall_s[i]:.0f}s (最差 {worst_s[i]:.0f}s) | 夹{lifts[i]}/3 放{places[i]}/3"
    col = "#15803D" if places[i] > 0 else ("#1E40AF" if lifts[i] >= 2 else C_DARK)
    ax1.text(x_txt, y[i], tag, va="center", ha="left", fontsize=8.3, fontweight="bold" if lifts[i] >= 2 else "normal", color=col)

ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)
ax1.spines["left"].set_color("#CBD5E1")
ax1.spines["bottom"].set_color("#CBD5E1")
ax1.grid(axis="x", linestyle="--", alpha=0.35, color="#94A3B8")
ax1.set_axisbelow(True)
ax1.set_yticks(y)
ax1.set_yticklabels(labels, fontsize=8.6)
ax1.set_xlim(0, 2550)
ax1.set_xlabel("单局墙钟耗时（秒，不含一次性模型与场景启动）", fontsize=10.5, fontweight="bold", color=C_DARK)
ax1.set_title("(a) 三轮 12 组对照总览：最差耗时从 1,884s 压至 271s（7.0×），但放盘仍卡在搬运阶段",
              fontsize=11.0, fontweight="bold", color=C_DARK, pad=12)
ax1.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=8.6)

# Right panel: Prefix Cache Hit Rate vs TTFT/turn + First-Lift Timing callout
ax2_names = ["W1 滑窗\n(C1–C4)", "W2-B\n锚点纯文", "W2-C/D\n切换头自适应", "W2-A\n640多轮", "W3-B\n640无损切换", "W3-C\n512无损切换"]
cache_pct = [0.0, 64.6, 86.4, 90.7, 89.0, 87.9]
ttft_s = [0.94, 0.326, 0.600, 0.513, 0.458, 0.399]
xc = np.arange(len(ax2_names))

bars = ax2.bar(xc, cache_pct, width=0.52, color="#3B82F6", alpha=0.85, label="Prefix Cache 命中率 (%)")
ax2.spines["top"].set_visible(False)
ax2.spines["left"].set_color("#CBD5E1")
ax2.spines["bottom"].set_color("#CBD5E1")
ax2.grid(axis="y", linestyle="--", alpha=0.35, color="#94A3B8")
ax2.set_axisbelow(True)
ax2.set_xticks(xc)
ax2.set_xticklabels(ax2_names, fontsize=8.5)
ax2.set_ylim(0, 118)
ax2.set_ylabel("vLLM Prefix Cache 命中率 (%)", fontsize=10.2, fontweight="bold", color="#1E40AF")

ax2_r = ax2.twinx()
ax2_r.spines["top"].set_visible(False)
ax2_r.spines["right"].set_color(C_RED)
ax2_r.plot(xc, ttft_s, color=C_RED, marker="o", lw=2.4, markersize=7.5, label="单步平均 TTFT (s)")
ax2_r.set_ylim(0, 1.35)
ax2_r.set_ylabel("单步平均 TTFT（秒，基线 3.58s）", fontsize=10.2, fontweight="bold", color=C_RED)
ax2_r.tick_params(axis="y", colors=C_RED)

for i in range(len(xc)):
    ax2.text(xc[i], cache_pct[i] + 2.0, f"{cache_pct[i]:.1f}%", ha="center", va="bottom",
             fontsize=8.3, fontweight="bold", color="#1E3A8A")
    y_off = 0.08 if i != 0 else 0.08
    ax2_r.text(xc[i], ttft_s[i] + y_off, f"{ttft_s[i]:.2f}s", ha="center", va="bottom",
               fontsize=8.2, fontweight="bold", color="#991B1B",
               bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="#FCA5A5", alpha=0.95, lw=0.8))

ax2.set_title("(b) 视觉记忆与无损切换：缓存命中 0%→90.7%，TTFT 3.58s→0.40s",
              fontsize=11.0, fontweight="bold", color=C_DARK, pad=12)

lines1, labels1 = ax2.get_legend_handles_labels()
lines2, labels2 = ax2_r.get_legend_handles_labels()
ax2.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=8.4)

# Bottom highlight annotation on ax2
fig.text(0.5, 0.015,
         "核心突破与硬天花板：① 语法约束解码 666/666 零畸形（开销仅 1%） · ② 暂停运动渲染 22 步仿真 163.7s→69.3s（物理 100% 一致） · "
         "③ Wave 3 全部 4 次有效抓起均在 42.8–59.9 秒内完成 · ④ 瓶颈已转移至抓后搬运/关节恢复（需将总步数压至 ≤20 步方能突破 120s 放盘）",
         ha="center", va="center", fontsize=8.8, fontweight="bold", color="#7F1D1D",
         bbox=dict(boxstyle="round,pad=0.4", facecolor="#FEF2F2", edgecolor="#FCA5A5"))

fig.suptitle("方向 5 三轮探索总览：自适应思考预算 + 视觉记忆压缩（Qwen3.8-27B-NVFP4，香蕉放盘 36 局）",
             fontsize=13.8, fontweight="bold", color=C_DARK, y=0.97)
plt.tight_layout(rect=[0, 0.06, 1, 0.93])
fig.savefig(OUT / "fig5_speed_pareto_waves1_3.png")
plt.close(fig)
print("Generated fig5_speed_pareto_waves1_3.png")
