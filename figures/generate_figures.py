from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image

plt.rcParams["font.sans-serif"] = ["Noto Sans CJK JP", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 180
plt.rcParams["savefig.dpi"] = 180

OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)

C_CLAIM = "#2563EB"
C_REPRO = "#DC2626"
C_DARK = "#1E293B"
C_MUTED = "#64748B"
C_GREEN = "#16A34A"
C_AMBER = "#D97706"
C_PURPLE = "#7C3AED"
C_SLATE = "#94A3B8"


def style_ax(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CBD5E1")
    ax.spines["bottom"].set_color("#CBD5E1")
    ax.tick_params(colors=C_DARK, labelsize=10)
    ax.grid(axis="y", linestyle="--", alpha=0.35, color="#94A3B8")
    ax.set_axisbelow(True)


# =============================================================================
# FIGURE 1: Zero-Shot Claim vs Reproduction Gap + Failure/Hallucination Breakdown
# =============================================================================
def make_fig1():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.6), gridspec_kw={"width_ratios": [1.35, 1.0]})
    fig.patch.set_facecolor("white")

    tasks = [
        "1.1.1\n抓黄瓜",
        "1.1.2\n拾方块",
        "1.1.3\n香蕉放盘",
        "1.2.1\n合笔记本",
        "1.2.2\n推抽屉",
        "1.3\n折毛巾",
        "六项总计\n(均值)",
    ]
    claim = np.array([93.3, 90.0, 66.7, 100.0, 93.3, 33.3, 79.4])
    claim_sd = np.array([5.8, 10.0, 15.3, 0.0, 5.8, 15.3, 0.0])
    repro = np.array([36.7, 20.0, 13.3, 83.3, 3.3, 0.0, 26.1])
    repro_sd = np.array([15.3, 0.0, 15.3, 11.5, 5.8, 0.0, 0.0])

    x = np.arange(len(tasks))
    w = 0.36

    ax1.bar(x - w/2, claim, w, yerr=claim_sd, capsize=3, color=C_CLAIM, alpha=0.9,
            label="论文宣称（真机 UR3 + Qwen-3.8-27B）", error_kw={"ecolor": "#1D4ED8", "lw": 1.2})
    ax1.bar(x + w/2, repro, w, yerr=repro_sd, capsize=3, color=C_REPRO, alpha=0.9,
            label="复现实测（Isaac Franka + Qwen3.5-397B, 180局）", error_kw={"ecolor": "#991B1B", "lw": 1.2})

    ax1.axvspan(len(tasks) - 1.5, len(tasks) - 0.5, color="#FEF2F2", zorder=0, alpha=0.7)
    ax1.axvline(len(tasks) - 1.5, color="#CBD5E1", linestyle=":", lw=1.2)

    for i in range(len(tasks)):
        c_top = claim[i] + (claim_sd[i] if i < 6 else 0)
        r_top = repro[i] + (repro_sd[i] if i < 6 else 0)
        ax1.text(x[i] - w/2, c_top + 1.8, f"{claim[i]:.1f}%", ha="center", va="bottom",
                 fontsize=8.6, fontweight="bold", color="#1E40AF")
        ax1.text(x[i] + w/2, r_top + 1.8, f"{repro[i]:.1f}%", ha="center", va="bottom",
                 fontsize=8.6, fontweight="bold", color="#991B1B")
        delta = repro[i] - claim[i]
        y_badge = max(c_top, r_top) + 11.0
        ax1.text(x[i], y_badge, f"{delta:+.1f} pp", ha="center", va="center",
                 fontsize=8.3, fontweight="bold", color="white",
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#B91C1C" if delta < -30 else "#D97706", edgecolor="none"))

    style_ax(ax1)
    ax1.set_xticks(x)
    ax1.set_xticklabels(tasks, fontsize=9.5)
    ax1.set_ylim(0, 124)
    ax1.set_ylabel("任务成功率 (%)", fontsize=11, fontweight="bold", color=C_DARK)
    ax1.set_title("(a) 零样本成功率：论文宣称 vs 复现实测（-53.3 pp 断崖）", fontsize=11.8, fontweight="bold", color=C_DARK, pad=12)
    ax1.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=True,
               facecolor="white", edgecolor="#E2E8F0", fontsize=8.8)

    # Right panel
    t_labels = ["1.3 折毛巾", "1.2.2 推抽屉", "1.1.3 香蕉放盘", "1.1.2 拾方块", "1.1.1 抓黄瓜", "1.2.1 合笔记本"]
    succ_cnt = np.array([0, 1, 4, 6, 11, 25])
    false_done = np.array([28, 19, 6, 21, 19, 3])
    no_action = np.array([2, 8, 14, 3, 0, 2])
    step_lim = np.array([0, 2, 6, 0, 0, 0])

    y = np.arange(len(t_labels))
    h = 0.56
    ax2.barh(y, succ_cnt, h, color=C_GREEN, alpha=0.9, label="物理成功 (47局, 26.1%)")
    ax2.barh(y, false_done, h, left=succ_cnt, color=C_REPRO, alpha=0.88, label="假阳性自判完成 (96局, 53.3%)")
    ax2.barh(y, no_action, h, left=succ_cnt + false_done, color=C_AMBER, alpha=0.9, label="思考耗尽/无动作 (29局, 16.1%)")
    ax2.barh(y, step_lim, h, left=succ_cnt + false_done + no_action, color=C_SLATE, alpha=0.9, label="达65步上限 (8局, 4.4%)")

    for i in range(len(t_labels)):
        if succ_cnt[i] >= 3:
            ax2.text(succ_cnt[i]/2, y[i], str(succ_cnt[i]), ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
        if false_done[i] >= 3:
            ax2.text(succ_cnt[i] + false_done[i]/2, y[i], str(false_done[i]), ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
        if no_action[i] >= 3:
            ax2.text(succ_cnt[i] + false_done[i] + no_action[i]/2, y[i], str(no_action[i]), ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)
        if step_lim[i] >= 3:
            ax2.text(succ_cnt[i] + false_done[i] + no_action[i] + step_lim[i]/2, y[i], str(step_lim[i]), ha="center", va="center", color="white", fontweight="bold", fontsize=9.5)

    style_ax(ax2)
    ax2.grid(axis="y", visible=False)
    ax2.grid(axis="x", linestyle="--", alpha=0.35, color="#94A3B8")
    ax2.set_yticks(y)
    ax2.set_yticklabels(t_labels, fontsize=9.5)
    ax2.set_xlim(0, 30)
    ax2.set_xlabel("局数（每任务共 30 局）", fontsize=10.5, fontweight="bold", color=C_DARK, labelpad=6)
    ax2.set_title("(b) 复现 180 局终局拆解：模型声明完成中 67.1% 是幻觉", fontsize=11.8, fontweight="bold", color=C_DARK, pad=12)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=True,
               facecolor="white", edgecolor="#E2E8F0", fontsize=8.5)

    fig.suptitle("EASG 零样本复现与论文宣称对比（Qwen3.5-397B-A17B 官方提示词全量 180 局）",
                 fontsize=14, fontweight="bold", color=C_DARK, y=0.97)
    plt.tight_layout(rect=[0, 0.08, 1, 0.93])
    fig.savefig(OUT / "fig1_zeroshot_gap.png")
    plt.close(fig)


# =============================================================================
# FIGURE 2: Hidden Cost, Latency & 99.45% Thinking Overhead
# =============================================================================
def make_fig2():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.2, 5.9), gridspec_kw={"width_ratios": [1.3, 1.0]})
    fig.patch.set_facecolor("white")

    tasks = ["1.2.1\n合笔记本", "1.3\n折毛巾", "1.1.1\n抓黄瓜", "1.1.2\n拾方块", "1.2.2\n推抽屉", "1.1.3\n香蕉放盘"]
    wait_min = np.array([37.3, 40.4, 46.7, 72.1, 99.5, 126.8])
    step_s = np.array([178.2, 143.9, 154.5, 177.2, 237.4, 195.3])
    cost_yuan = np.array([1.59, 1.84, 1.86, 3.37, 6.62, 9.78])

    x = np.arange(len(tasks))
    ax1.bar(x, wait_min, width=0.52, color=C_CLAIM, alpha=0.84, label="单局纯 API 等待时间（分钟）")
    style_ax(ax1)
    ax1.set_xticks(x)
    ax1.set_xticklabels(tasks, fontsize=9.5)
    ax1.set_ylim(0, 155)
    ax1.set_ylabel("单局平均 API 等待时间（分钟）", fontsize=10.5, fontweight="bold", color="#1E40AF")

    ax1_r = ax1.twinx()
    ax1_r.spines["top"].set_visible(False)
    ax1_r.spines["right"].set_color(C_REPRO)
    ax1_r.plot(x, cost_yuan, color=C_REPRO, marker="o", lw=2.6, markersize=8, zorder=5, label="有效计分单局 API 费用（元）")
    ax1_r.set_ylim(0, 14.0)
    ax1_r.set_ylabel("单局有效 API 费用（¥ / 局）", fontsize=10.5, fontweight="bold", color=C_REPRO)
    ax1_r.tick_params(axis="y", colors=C_REPRO)

    for i in range(len(tasks)):
        ax1.text(x[i], wait_min[i] + 2.8, f"{wait_min[i]:.0f}m\n({step_s[i]:.0f}s/步)",
                 ha="center", va="bottom", fontsize=8.4, color="#1E3A8A", fontweight="bold")
        # Place red cost pills cleanly BELOW the red dots on tall bars so zero overlap with top bar text
        offset = -0.85 if i >= 4 else 0.72
        ax1_r.text(x[i], cost_yuan[i] + offset, f"¥{cost_yuan[i]:.2f}", ha="center", va="center",
                   fontsize=8.5, color="#991B1B", fontweight="bold", zorder=6,
                   bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#FCA5A5", alpha=0.95, lw=0.9))

    ax1.set_title("(a) 论文未报告的零样本时间与经济代价（均 186.5 s/步 ≈ 0.005 Hz）", fontsize=11.5, fontweight="bold", color=C_DARK, pad=12)
    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_r.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True, facecolor="white", edgecolor="#E2E8F0", fontsize=8.8)

    # Right panel
    ax2.axis("off")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.set_title("(b) 输出 Token 极度冗余与总账单构成", fontsize=11.5, fontweight="bold", color=C_DARK, pad=12)

    ax2.text(0.3, 8.95, "有效 180 局输出 Token 构成（总计 3,977 万 Token）", fontsize=10.2, fontweight="bold", color=C_DARK)
    ax2.add_patch(patches.FancyBboxPatch((0.3, 7.65), 9.0, 0.9, boxstyle="round,pad=0.05", facecolor="#F59E0B", edgecolor="none"))
    ax2.add_patch(patches.Rectangle((9.15, 7.65), 0.25, 0.9, facecolor=C_GREEN, edgecolor="none"))
    ax2.text(4.6, 8.1, "思考链 Token：3,955 万（99.45%）\n平均每步 9,693 Token", ha="center", va="center",
             color="white", fontweight="bold", fontsize=9.8)
    ax2.annotate("实际动作文本：21 万（0.53%）\n平均每步仅 ~52 Token",
                 xy=(9.27, 7.65), xytext=(5.4, 6.35),
                 arrowprops=dict(arrowstyle="->", color=C_GREEN, lw=1.8),
                 fontsize=9.2, fontweight="bold", color="#15803D",
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="#F0FDF4", edgecolor=C_GREEN, lw=1.0))

    ax2.text(0.3, 5.15, "全批次百炼估算费用：¥1,220.05（6,587 次请求，3.78 亿输入 Token）", fontsize=10.0, fontweight="bold", color=C_DARK)
    w_scored = 9.1 * (752.05 / 1220.05)
    w_retry = 9.1 * (468.00 / 1220.05)
    ax2.add_patch(patches.FancyBboxPatch((0.3, 3.95), w_scored - 0.08, 0.85, boxstyle="round,pad=0.04", facecolor=C_CLAIM, edgecolor="none"))
    ax2.add_patch(patches.FancyBboxPatch((0.3 + w_scored, 3.95), w_retry, 0.85, boxstyle="round,pad=0.04", facecolor=C_SLATE, edgecolor="none"))
    ax2.text(0.3 + w_scored/2, 4.38, "180局有效计分\n¥752.05 (61.6%)", ha="center", va="center", color="white", fontweight="bold", fontsize=9.0)
    ax2.text(0.3 + w_scored + w_retry/2, 4.38, "247次中断/崩溃重试\n¥468.00 (38.4%)", ha="center", va="center", color="white", fontweight="bold", fontsize=8.8)

    box_txt = (
        "关键隐性成本事实：\n"
        "• 控制频率差距：EASG 零样本 ~0.0054 Hz vs 专用 VLA 10–50 Hz（慢 3–4 个数量级）\n"
        "• 上下文平方爆炸：保留连续多轮视觉历史，单局输入高达 308 万 Token（1.1.3 香蕉）\n"
        "• 阶梯加价惩罚：436 次有效请求超过 128k 上下文阈值，单价直接暴涨 2.5 倍\n"
        "• 思考截断死循环：26/29 次“无动作中止”因 4,096 预算全耗在思考链中"
    )
    ax2.text(0.3, 0.35, box_txt, fontsize=8.8, color=C_DARK, va="bottom", linespacing=1.55,
             bbox=dict(boxstyle="round,pad=0.55", facecolor="#FEF2F2", edgecolor="#FCA5A5", lw=1.2))

    fig.suptitle("零样本“免动作预训练”的真实代价：速度、算力冗余与 API 账单",
                 fontsize=14, fontweight="bold", color=C_DARK, y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(OUT / "fig2_cost_latency_gap.png")
    plt.close(fig)


# =============================================================================
# FIGURE 3: Concrete Real Example — Paper §3.2 vs Official libero-finetune Code
# =============================================================================
def make_fig3():
    R_b_tcp = np.array([[0.0, 1.0, 0.0],
                        [1.0, 0.0, 0.0],
                        [0.0, 0.0, -1.0]])
    dp_base = np.array([1.25, -0.40, 0.10])
    dw_base = np.array([0.00, 1.30, -0.25])
    dp_tcp = R_b_tcp.T @ dp_base
    d_cm = float(np.linalg.norm(dp_tcp))
    v_tcp = dp_tcp / d_cm
    dw_tcp = R_b_tcp.T @ dw_base
    ang_deg = float(np.linalg.norm(dw_tcp))
    axis_tcp = dw_tcp / ang_deg

    libero_tcp_img = Image.open(OUT / "tmp/libero_frame.png")
    ext_img = libero_tcp_img.crop((0, 0, 128, 128))
    wrist_tcp_img = libero_tcp_img.crop((128, 0, 256, 128))

    cs_img = Image.open(OUT.parent / "data/libero_finetune/isaac_diagnosis_20261209/camera_swap.png")
    cw, ch = cs_img.size
    raw_libero_pair = cs_img.crop((int(cw * 0.022), int(ch * 0.108), int(cw * 0.483), int(ch * 0.538)))

    fig = plt.figure(figsize=(15.6, 9.6))
    fig.patch.set_facecolor("white")
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.90])
    ax.axis("off")
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)

    fig.suptitle("libero-finetune 论文宣称 vs 开源代码不一致：同一物理动作步的真实拆解",
                 fontsize=14.5, fontweight="bold", color=C_DARK, y=0.968)

    ax.add_patch(patches.FancyBboxPatch((1.5, 92.2), 97.0, 6.2, boxstyle="round,pad=0.35",
                                        facecolor="#EFF6FF", edgecolor="#93C5FD", lw=1.2))
    ax.text(50, 95.3,
            "同一个 LIBERO-Spatial 真实动作步（Panda 夹爪朝下）：基座系位移 Δp = (+1.25, -0.40, +0.10) cm，"
            "基座系旋转 Δω = (0.00, +1.30, -0.25)°，夹爪全开 (1.00)",
            ha="center", va="center", fontsize=10.2, fontweight="bold", color="#1E3A8A")

    # LEFT CARD
    ax.add_patch(patches.FancyBboxPatch((1.5, 3.0), 46.8, 86.2, boxstyle="round,pad=0.45",
                                        facecolor="#F8FAFC", edgecolor=C_CLAIM, lw=2.0))
    ax.add_patch(patches.FancyBboxPatch((1.5, 83.0), 46.8, 6.2, boxstyle="round,pad=0.25",
                                        facecolor=C_CLAIM, edgecolor="none"))
    ax.text(24.9, 86.1, "论文 §3.2 宣称的统一 EASG 接口（复现分支 libero-finetune-easg）",
            ha="center", va="center", fontsize=10.6, fontweight="bold", color="white")

    # RIGHT CARD
    ax.add_patch(patches.FancyBboxPatch((51.7, 3.0), 46.8, 86.2, boxstyle="round,pad=0.45",
                                        facecolor="#FEF2F2", edgecolor=C_REPRO, lw=2.0))
    ax.add_patch(patches.FancyBboxPatch((51.7, 83.0), 46.8, 6.2, boxstyle="round,pad=0.25",
                                        facecolor=C_REPRO, edgecolor="none"))
    ax.text(75.1, 86.1, "官方开源 libero-finetune 实际代码（convert_libero_hdf5.py）",
            ha="center", va="center", fontsize=10.6, fontweight="bold", color="white")

    # --- SECTION 1 headers (cleanly ABOVE inset images) ---
    ax.text(3.2, 79.2, "① 观测输入：带 TCP 坐标轴视觉接地（论文宣称）", fontsize=10.0, fontweight="bold", color="#1E40AF")
    ax.text(53.4, 79.2, "① 观测输入：纯原始双 RGB + 显式基座本体位姿文本", fontsize=10.0, fontweight="bold", color="#991B1B")

    # Inset image boxes lowered cleanly to y=0.525..0.665 (top title ~0.680, while header ① is at 0.733!)
    ax_img_l1 = fig.add_axes([0.055, 0.525, 0.135, 0.145])
    ax_img_l1.imshow(ext_img); ax_img_l1.set_xticks([]); ax_img_l1.set_yticks([])
    ax_img_l1.set_title("外部相机 RGB", fontsize=8.8, color=C_DARK, pad=4)

    ax_img_l2 = fig.add_axes([0.205, 0.525, 0.135, 0.145])
    ax_img_l2.imshow(wrist_tcp_img); ax_img_l2.set_xticks([]); ax_img_l2.set_yticks([])
    ax_img_l2.set_title("腕部图 + TCP 三轴投影", fontsize=8.8, color=C_CLAIM, fontweight="bold", pad=4)
    for sp in ax_img_l2.spines.values(): sp.set_edgecolor(C_CLAIM); sp.set_linewidth(2)

    ax.text(36.3, 64.2, "论文宣称：\n• 腕图画 X/Y/Z 轴\n• 沿 +Z 标深度\n• 无需学基座系\n  与本体映射",
            fontsize=8.6, color=C_DARK, va="center", linespacing=1.45,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#BFDBFE"))

    ax_img_r = fig.add_axes([0.533, 0.525, 0.245, 0.145])
    ax_img_r.imshow(raw_libero_pair); ax_img_r.set_xticks([]); ax_img_r.set_yticks([])
    ax_img_r.set_title("无坐标轴、无深度的 128×128 原始双 RGB", fontsize=8.8, color=C_REPRO, fontweight="bold", pad=4)
    for sp in ax_img_r.spines.values(): sp.set_edgecolor(C_REPRO); sp.set_linewidth(2)

    ax.text(79.8, 64.2, "代码实际注入：\n• EEF_POSITION_M=\n  0:0.1234,1:0.0456...\n• EEF_AXIS_ANGLE_RAD=\n  0:3.1416,0:0.0000...\n（显式基座本体位姿！）",
            fontsize=8.2, color="#7F1D1D", va="center", linespacing=1.4,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="white", edgecolor="#FECACA"))

    # --- SECTION 2: Output Action Format Anatomy ---
    ax.text(3.2, 51.5, "② 动作输出：TCP 局部系 · 4 字段 · 显式 +/-（约 49 Token）", fontsize=10.0, fontweight="bold", color="#1E40AF")
    ax.text(53.4, 51.5, "② 动作输出：Base 基座系 · 7 字段含假左臂 · sign_bit:mag（100 Token）", fontsize=10.0, fontweight="bold", color="#991B1B")

    l_segs = [
        ("0", "状态", "#475569", 3.2, 3.0),
        (f"{v_tcp[0]:+.2f},{v_tcp[1]:+.2f},{v_tcp[2]:+.2f},{d_cm:+.2f}", "TCP 单位方向 + 距离(cm)", "#2563EB", 7.2, 16.5),
        (f"{axis_tcp[0]:+.2f},{axis_tcp[1]:+.2f},{axis_tcp[2]:+.2f},{ang_deg:+.2f}", "TCP 单位轴 + 角度(°)", "#7C3AED", 24.7, 16.5),
        ("+1.00", "夹爪", "#16A34A", 42.2, 4.8),
    ]
    for txt, lbl, col, x0, w0 in l_segs:
        ax.add_patch(patches.FancyBboxPatch((x0, 42.8), w0, 5.2, boxstyle="round,pad=0.22",
                                            facecolor=col, edgecolor="none", alpha=0.92))
        ax.text(x0 + w0/2, 45.4, txt, ha="center", va="center", color="white",
                fontsize=7.6, fontweight="bold", family="monospace")
        ax.text(x0 + w0/2, 39.8, lbl, ha="center", va="center", color=col, fontsize=8.0, fontweight="bold")
    for xsep in [6.7, 24.2, 41.7]:
        ax.text(xsep, 45.4, "|", ha="center", va="center", color=C_DARK, fontsize=11, fontweight="bold")

    ax.text(3.2, 33.8,
            "• 坐标系：夹爪中心 TCP 局部系（随末端旋转而变）\n"
            "• 参数化：单位方向向量 (vx,vy,vz) + 标量距离 d (cm)；单位旋转轴 + 角度 (°)\n"
            "• 符号编码：显式 + / - 号，保留两位小数\n"
            "• 隐患：拆分方向与距离在 0.8B 上会产出零方向配正距离等非法动作（11局解析终止）",
            fontsize=8.4, color=C_DARK, va="top", linespacing=1.55)

    r_row1 = [
        ("0", "状态", "#475569", 53.4, 2.8),
        ("0:0.00,0:0.00,0:0.00 | 0:0.00,0:0.00,0:0.00 | 0:0.00", "占位假左臂（3 个完整字段永远输出全 0！）", "#9CA3AF", 57.2, 39.5),
    ]
    for txt, lbl, col, x0, w0 in r_row1:
        ax.add_patch(patches.FancyBboxPatch((x0, 44.6), w0, 4.2, boxstyle="round,pad=0.2",
                                            facecolor=col, edgecolor="none", alpha=0.92))
        ax.text(x0 + w0/2, 46.7, txt, ha="center", va="center", color="white",
                fontsize=7.5, fontweight="bold", family="monospace")
        ax.text(x0 + w0/2, 42.3, lbl, ha="center", va="center", color="#6B7280", fontsize=7.8, fontweight="bold")
    ax.text(56.7, 46.7, "|", ha="center", va="center", color=C_DARK, fontsize=10, fontweight="bold")

    r_row2 = [
        ("0:1.25,1:0.40,0:0.10", "Base 系 Δx,Δy,Δz (cm)", "#DC2626", 53.4, 17.5),
        ("0:0.00,0:1.30,1:0.25", "Base 系轴角向量 (°)", "#EA580C", 72.0, 17.5),
        ("0:1.00", "夹爪", "#16A34A", 90.6, 6.1),
    ]
    for txt, lbl, col, x0, w0 in r_row2:
        ax.add_patch(patches.FancyBboxPatch((x0, 35.4), w0, 4.2, boxstyle="round,pad=0.2",
                                            facecolor=col, edgecolor="none", alpha=0.92))
        ax.text(x0 + w0/2, 37.5, txt, ha="center", va="center", color="white",
                fontsize=7.6, fontweight="bold", family="monospace")
        ax.text(x0 + w0/2, 33.1, lbl, ha="center", va="center", color=col, fontsize=7.9, fontweight="bold")
    for xsep in [71.45, 90.05]:
        ax.text(xsep, 37.5, "|", ha="center", va="center", color=C_DARK, fontsize=10, fontweight="bold")

    ax.text(53.4, 30.2,
            "• 源码实锤：convert_libero_hdf5.py 第 358 行写明 \"robosuite_base_frame\"\n"
            "• 参数化：直接缩放 7D OSC_POSE 向量，不做方向/距离拆分，不转 TCP 坐标系\n"
            "• 符号编码：用 0:正 / 1:负 的 sign_bit:magnitude 编码，而非论文的 +/- 号\n"
            "• 兼容双臂训练器：硬编码整整三段全零左臂字段，长度翻倍（100 vs 49 Token）",
            fontsize=8.4, color="#7F1D1D", va="top", linespacing=1.55)

    # --- SECTION 3 ---
    ax.add_patch(patches.FancyBboxPatch((3.2, 5.2), 43.4, 10.5, boxstyle="round,pad=0.35",
                                        facecolor="white", edgecolor="#93C5FD", lw=1.2))
    ax.text(4.4, 13.3, "③ 训练损失：论文 Eq. (11)", fontsize=9.5, fontweight="bold", color="#1E40AF")
    ax.text(4.4, 7.2, "宣称使用标准因果语言模型交叉熵 L_CE，\n不涉及任何针对符号位或数字位的特殊辅助损失。",
            fontsize=8.6, color=C_DARK, linespacing=1.45)

    ax.add_patch(patches.FancyBboxPatch((53.4, 5.2), 43.4, 10.5, boxstyle="round,pad=0.35",
                                        facecolor="white", edgecolor="#FCA5A5", lw=1.2))
    ax.text(54.6, 13.3, "③ 训练损失：官方 finetune.py 实际实现", fontsize=9.5, fontweight="bold", color="#991B1B")
    ax.text(54.6, 7.2, "四项加权损失 (5, 5, 1, 1)：回答 CE × 5 + 夹爪字段 CE × 5\n+ 符号位格式损失 -log(P(0)+P(1)) × 1 + 数字位格式损失 × 1。",
            fontsize=8.6, color="#7F1D1D", linespacing=1.45)

    fig.savefig(OUT / "fig3_paper_vs_code_example.png")
    plt.close(fig)


# =============================================================================
# FIGURE 4: LIBERO Staircase (Closer to Paper -> Worse!) + Cross-Sim Collapse
# =============================================================================
def make_fig4():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15.5, 6.4), gridspec_kw={"width_ratios": [1.3, 1.0]})
    fig.patch.set_facecolor("white")

    labels = [
        "论文表 5 宣称\n(未说明为Base)",
        "官方随库 LoRA\n(Base 7字段)",
        "本地复现 Base\n(70ep, 136k步)",
        "按论文改 TCP\n(同数据/136k步)",
        "TCP + 轴图\n(双图, A800)",
        "TCP + 完整三图\n(论文视觉接地)",
    ]
    vals = np.array([92.5, 91.46, 79.58, 76.46, 68.75, 56.04])
    colors = [C_CLAIM, "#3B82F6", "#6366F1", C_AMBER, "#EA580C", C_REPRO]

    x = np.arange(len(labels))
    ax1.bar(x, vals, width=0.56, color=colors, alpha=0.92, edgecolor="white", lw=1.2)

    # Trend arrow cleanly ABOVE all bar value labels
    ax1.annotate("", xy=(5.15, 67.0), xytext=(1.25, 102.0),
                 arrowprops=dict(arrowstyle="->", color="#991B1B", lw=2.3, ls="--"))
    ax1.text(3.65, 95.5, "越贴近论文 EASG 设计\n成功率反而一路下跌（-36.5 pp）",
             ha="center", va="center", fontsize=9.0, fontweight="bold", color="#991B1B",
             rotation=-16, bbox=dict(boxstyle="round,pad=0.32", facecolor="#FEF2F2", edgecolor="#FCA5A5"))

    deltas = ["基准", "-1.0 pp", "-11.9 pp\n(vs官方)", "-3.1 pp\n(vs Base)", "-7.7 pp", "-12.7 pp"]
    for i, (v, d) in enumerate(zip(vals, deltas)):
        ax1.text(x[i], v + 1.5, f"{v:.1f}%", ha="center", va="bottom", fontsize=9.6, fontweight="bold", color=C_DARK)
        if i >= 2:
            ax1.text(x[i], v / 2, d, ha="center", va="center", fontsize=8.3, fontweight="bold", color="white")

    style_ax(ax1)
    ax1.set_xticks(x)
    ax1.set_xticklabels(labels, fontsize=8.8)
    ax1.set_ylim(0, 116)
    ax1.set_ylabel("LIBERO-Spatial 成功率 (%，各 480 局)", fontsize=10.5, fontweight="bold", color=C_DARK)
    ax1.set_title("(a) LIBERO-Spatial 受控阶梯：论文方法全面弱于开源 Base Frame", fontsize=11.5, fontweight="bold", color=C_DARK, pad=12)

    # Right panel
    metrics = ["主轴坍缩为\n+Y / +Z", "输出完全开爪\n(gripper=1)", "控制器执行报错\n(IK/关节未到位)"]
    train_vals = np.array([39.35, 45.28, 0.0])
    libero_vals = np.array([53.91, 49.36, 0.02])
    isaac_vals = np.array([99.34, 89.85, 93.12])

    xm = np.arange(len(metrics))
    wm = 0.25
    ax2.bar(xm - wm, train_vals, wm, color="#94A3B8", label="LIBERO 训练标签 (62,250步)")
    ax2.bar(xm, libero_vals, wm, color=C_CLAIM, alpha=0.88, label="LIBERO 域内推理 (145,483步)")
    ax2.bar(xm + wm, isaac_vals, wm, color=C_REPRO, alpha=0.92, label="Isaac 跨域迁移 (916步)")

    for i in range(len(metrics)):
        ax2.text(xm[i] - wm, train_vals[i] + 1.5, f"{train_vals[i]:.1f}%", ha="center", va="bottom", fontsize=8.2, color="#475569", fontweight="bold")
        ax2.text(xm[i], libero_vals[i] + 1.5, f"{libero_vals[i]:.1f}%", ha="center", va="bottom", fontsize=8.2, color="#1E40AF", fontweight="bold")
        ax2.text(xm[i] + wm, isaac_vals[i] + 1.5, f"{isaac_vals[i]:.1f}%", ha="center", va="bottom", fontsize=8.6, color="#991B1B", fontweight="bold")

    style_ax(ax2)
    ax2.set_xticks(xm)
    ax2.set_xticklabels(metrics, fontsize=9.5)
    ax2.set_ylim(0, 122)
    ax2.set_ylabel("占比 (%)", fontsize=10.5, fontweight="bold", color=C_DARK)
    ax2.set_title("(b) 跨仿真迁移实证：并非泛化，而是动作彻底坍缩", fontsize=11.5, fontweight="bold", color=C_DARK, pad=12)

    # Top callout cleanly with ZERO legend overlap (legend moved below x-axis)
    ax2.text(0.5, 0.96, "因果实锤：失败香蕉回放也能撞关抽屉；互换指令方向余弦 0.974–0.997",
             transform=ax2.transAxes, ha="center", va="top", fontsize=8.2, color="#7F1D1D", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.3", facecolor="#FEF2F2", edgecolor="#FCA5A5"))
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=True,
               facecolor="white", edgecolor="#E2E8F0", fontsize=8.3)

    fig.suptitle("微调阶段深度审计：论文 TCP/视觉接地反而掉点，跨仿真退化为盲压坍缩",
                 fontsize=14, fontweight="bold", color=C_DARK, y=0.97)
    plt.tight_layout(rect=[0, 0.08, 1, 0.93])
    fig.savefig(OUT / "fig4_libero_staircase_and_collapse.png")
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    make_fig3()
    make_fig4()
    print("Regenerated all 4 clean figures!")
