# -*- coding: utf-8 -*-
"""Sinh 5 hinh PNG dung trong baocao.txt, doc du lieu tu qa/*.csv va result_v2/.
Chay tu thu muc goc du an (F:\\VQA) vi dung duong dan tuong doi 'qa/', 'result_v2/'."""
import os, re
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from collections import Counter

OUT_DIR = "baocao_figures"
os.makedirs(OUT_DIR, exist_ok=True)

BLUE = "#2a78d6"; AQUA = "#1baf7a"; RED = "#e34948"; AMBER = "#d99a2b"; GREY = "#c3c2b7"
INK = "#0b0b0b"; INK_SEC = "#52514e"; AXIS = "#c3c2b7"; GRID = "#e1e0d9"; SURFACE = "#fcfcfb"
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Segoe UI", "DejaVu Sans", "Arial"],
    "axes.edgecolor": AXIS, "axes.labelcolor": INK_SEC, "text.color": INK,
    "xtick.color": INK_SEC, "ytick.color": INK_SEC,
})

WHAT_QIDS = {"Q2", "Q5", "Q8"}
DERIVED_BIN = {"Q4"}
QS = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Q7", "Q8", "Q9", "Q10"]


def normalize(s):
    s = str(s).strip().lower()
    s = re.sub(r"\s*/\s*", "/", s)
    return re.sub(r"\s+", " ", s)


def atomic_set(s):
    return set(t.strip() for t in normalize(s).split(" và ") if t.strip())


def to_binary(a):
    return "không" if normalize(a) in {"không", "không có"} else "có"


def answer_atoms(qid, ans):
    return {to_binary(ans)} if qid in DERIVED_BIN else atomic_set(ans)


# ============================================================
# FIG 1: phan bo nhan mat can bang theo tung cau (100% stacked)
# ============================================================
def fig_imbalance():
    tr = pd.read_csv("qa/train.csv"); va = pd.read_csv("qa/val.csv"); te = pd.read_csv("qa/test.csv")
    alld = pd.concat([tr, va, te]); alld["qid"] = alld["qid"].astype(str)
    palette = [BLUE, AQUA, AMBER, "#7c5cd0", RED, "#5a5a55"]
    fig, ax = plt.subplots(figsize=(12, 6.5), facecolor=SURFACE); ax.set_facecolor(SURFACE)
    for yi, q in enumerate(QS[::-1]):
        sub = alld[alld["qid"] == q]; c = Counter()
        for a in sub["answer"]:
            for at in answer_atoms(q, a):
                c[at] += 1
        tot = sum(c.values())
        items = sorted(c.items(), key=lambda x: -x[1])
        left = 0
        for k, (lab, cnt) in enumerate(items):
            w = 100 * cnt / tot
            ax.barh(yi, w, left=left, color=palette[k % len(palette)], edgecolor=SURFACE, linewidth=1.2)
            if w >= 6:
                ax.text(left + w / 2, yi, f"{lab}\n{w:.0f}%", ha="center", va="center",
                        fontsize=7.4, color="white", fontweight="bold")
            left += w
    ax.set_yticks(range(len(QS))); ax.set_yticklabels(QS[::-1], fontsize=10, fontweight="bold")
    ax.set_xlim(0, 100); ax.set_xlabel("Tỷ lệ phần trăm nhãn trong mỗi câu hỏi (%)")
    ax.set_title("Phân bố nhãn theo từng câu hỏi — bộ dữ liệu mất cân bằng rõ rệt",
                  fontsize=13, color=INK, loc="left", fontweight="bold", pad=12)
    ax.spines[["top", "right", "left"]].set_visible(False); ax.spines["bottom"].set_color(AXIS)
    ax.tick_params(length=0)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig2_imbalance.png", dpi=170, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print("saved fig2_imbalance.png")


# ============================================================
# FIG 2: tien trinh ket qua qua cac mo hinh (main results)
# ============================================================
def fig_main_results():
    models = ["Prior\n(majority)", "PhoBERT+ViT-L\n(shared)", "ViT-L/14 FT\n2 block (Kaggle)",
              "ViT-L/14 FT\n+Focal (Kaggle)", "Qwen2.5-VL\nzero-shot", "Qwen2.5-VL\nQLoRA FT",
              "Qwen + Two-stage\ncRT (r3_ep2)"]
    what = [0.1475, 0.6760, 0.7465, 0.7230, 0.3497, 0.8307, 0.8809]
    single = [0.3844, 0.7172, 0.7308, 0.7378, 0.4584, 0.8668, 0.8931]
    x = np.arange(len(models)); w = 0.38
    fig, ax = plt.subplots(figsize=(13, 5.5), facecolor=SURFACE); ax.set_facecolor(SURFACE)
    b1 = ax.bar(x - w / 2, what, w, label="what F1-macro (Q2/Q5/Q8)", color=BLUE)
    b2 = ax.bar(x + w / 2, single, w, label="single F1-macro (7 câu còn lại)", color=AQUA)
    for b in list(b1) + list(b2):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.01, f"{b.get_height():.2f}",
                 ha="center", fontsize=8, color=INK_SEC)
    ax.set_xticks(x); ax.set_xticklabels(models, fontsize=8.3)
    ax.set_ylim(0, 1.0); ax.set_ylabel("F1-macro")
    ax.set_title("Tiến trình kết quả qua các mô hình — trên toàn bộ tập test",
                  fontsize=13, color=INK, loc="left", fontweight="bold", pad=12)
    ax.legend(frameon=False, fontsize=9, loc="upper left")
    ax.spines[["top", "right"]].set_visible(False); ax.spines["left"].set_color(AXIS); ax.spines["bottom"].set_color(AXIS)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig5_main_results.png", dpi=170, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print("saved fig5_main_results.png")


# ============================================================
# FIG 3: duong cong loss huan luyen Two-stage cRT (log Kaggle that)
# ============================================================
def fig_train_loss():
    r2 = [0.0533, 0.05668, 0.04787, 0.05751, 0.0571, 0.07087, 0.06083, 0.05026, 0.07375, 0.04435,
          0.05459, 0.05102, 0.05647, 0.04825, 0.04271, 0.05778, 0.04139, 0.05135, 0.03802, 0.04078]
    r4 = [0.05374, 0.07163, 0.04804, 0.04336, 0.04455, 0.05152, 0.04428, 0.06449, 0.04659, 0.03908,
          0.04995, 0.04442, 0.0396, 0.05041, 0.05691, 0.04721, 0.04744, 0.04171, 0.04275, 0.04639,
          0.07725, 0.04914, 0.0359, 0.03996, 0.03802, 0.05036]
    r3e2 = [0.05504, 0.05332, 0.03472, 0.04171, 0.04807, 0.0458, 0.05051, 0.06079, 0.04379, 0.0509,
            0.06063, 0.04284, 0.06033, 0.04479, 0.04403, 0.06125, 0.0611, 0.05602, 0.04962, 0.06332,
            0.04875, 0.05912, 0.05303, 0.04717, 0.04, 0.02651, 0.03131, 0.03449, 0.03442, 0.02613,
            0.03204, 0.03288, 0.03394, 0.03431, 0.03624, 0.03633, 0.02475, 0.03915, 0.03185, 0.02876,
            0.021, 0.02931, 0.02724, 0.02374, 0.02833, 0.02095, 0.03201, 0.02933, 0.02225]

    def xs(y):
        return [(i + 1) * 50 for i in range(len(y))]

    fig, ax = plt.subplots(figsize=(9, 5.5), facecolor=SURFACE); ax.set_facecolor(SURFACE)
    ax.plot(xs(r2), r2, color=BLUE, lw=1.8, label="RATIO_CAP=2,0")
    ax.plot(xs(r4), r4, color=AMBER, lw=1.8, label="RATIO_CAP=4,0")
    ax.plot(xs(r3e2), r3e2, color=AQUA, lw=1.8, label="RATIO_CAP=3,0 (2 epoch, tốt nhất)")
    ax.set_title("Two-stage cRT — đường cong loss huấn luyện (giai đoạn 2)",
                  fontsize=13, color=INK, loc="left", fontweight="bold", pad=12)
    ax.set_xlabel("Bước huấn luyện"); ax.set_ylabel("Train loss"); ax.set_ylim(0, 0.09)
    ax.legend(frameon=False, fontsize=9.5)
    ax.spines[["top", "right"]].set_visible(False); ax.spines["left"].set_color(AXIS); ax.spines["bottom"].set_color(AXIS)
    ax.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig6_train_loss.png", dpi=170, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print("saved fig6_train_loss.png")


# ============================================================
# FIG 4: ablation Two-stage cRT (quet RATIO_CAP & epoch)
# ============================================================
def fig_ablation():
    configs = ["Baseline\n(mẫu 150/câu)", "r2_ep1\n(ratio=2.0)", "r3_ep1\n(ratio=3.0,1ep)",
               "r3_ep2\n(ratio=3.0,2ep)", "r4_ep1\n(ratio=4.0)"]
    what = [0.8310, 0.8722, 0.8680, 0.8809, 0.8670]
    single_f1 = [0.8670, 0.8921, 0.8920, 0.8931, 0.9014]
    single_em = [0.9330, 0.9325, 0.9350, 0.9342, 0.9409]

    fig, axes = plt.subplots(1, 3, figsize=(14, 5), facecolor=SURFACE)
    metrics = [("what F1-macro (Q2/Q5/Q8)", what),
               ("single F1-macro (Q1/Q3/Q4/Q6/Q7/Q9/Q10)", single_f1),
               ("single Exact-Match", single_em)]
    colors = [GREY, BLUE, BLUE, AQUA, BLUE]  # highlight r3_ep2 = best overall
    for ax, (title, vals) in zip(axes, metrics):
        ax.set_facecolor(SURFACE)
        bars = ax.bar(range(len(configs)), vals, color=colors, width=0.6)
        best_i = int(np.argmax(vals))
        bars[best_i].set_color(AQUA)
        for i, v in enumerate(vals):
            ax.text(i, v + 0.003, f"{v:.3f}", ha="center", fontsize=9, color=INK,
                     fontweight="bold" if i == best_i else "normal")
        ax.set_xticks(range(len(configs))); ax.set_xticklabels(configs, fontsize=8)
        ax.set_ylim(0.80, 0.96)
        ax.set_title(title, fontsize=10.5, color=INK, loc="left")
        ax.spines[["top", "right"]].set_visible(False)
        ax.spines["left"].set_color(AXIS); ax.spines["bottom"].set_color(AXIS)
        ax.yaxis.grid(True, color=GRID, linewidth=0.8); ax.set_axisbelow(True)
        ax.tick_params(length=0)
    fig.suptitle("Ablation Two-stage cRT — quét RATIO_CAP và số epoch (toàn bộ 3891 mẫu test)",
                  fontsize=13, color=INK, fontweight="bold", x=0.02, ha="left", y=1.02)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig7_ablation.png", dpi=170, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print("saved fig7_ablation.png")


# ============================================================
# FIG 5: Two-stage cRT (r3_ep2) tac dong len recall tung nhan
# ============================================================
def fig_twostage_perclass():
    base_path = "result_imbalanced/seqbias_base_per_class_recall.csv"
    r3_path = "result_v2/qwen_ablation_b_ket_qua/qwen_ablation_r3_ep2_per_class_recall.csv"
    if not (os.path.exists(base_path) and os.path.exists(r3_path)):
        print("!! BO QUA fig8_twostage_perclass.png — thieu file:", base_path, "hoac", r3_path)
        return
    base = pd.read_csv(base_path)
    r3 = pd.read_csv(r3_path)
    m = base.merge(r3, on=["qid", "label"], suffixes=("_base", "_r3"))
    m["delta"] = m["recall_r3"] - m["recall_base"]
    m = m.sort_values("delta").reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(11, 9.5), facecolor=SURFACE); ax.set_facecolor(SURFACE)
    labels = [f"{r.qid} — {r.label} (n={int(r.n_base)})" for r in m.itertuples()]
    colors = [RED if d < -0.02 else (AQUA if d > 0.02 else GREY) for d in m["delta"]]
    y = range(len(m))
    ax.barh(y, m["delta"] * 100, color=colors, height=0.62)
    for yi, d, b0, b1 in zip(y, m["delta"] * 100, m["recall_base"], m["recall_r3"]):
        a = "left" if d >= 0 else "right"; off = 1.1 if d >= 0 else -1.1
        ax.text(d + off, yi, f"{b0*100:.0f}%→{b1*100:.0f}%", va="center", ha=a, fontsize=7.5, color=INK_SEC)
    ax.set_yticks(list(y)); ax.set_yticklabels(labels, fontsize=8.2)
    ax.axvline(0, color=AXIS, lw=1)
    ax.set_xlabel("Thay đổi Recall (điểm %) — Two-stage cRT (r3_ep2) so với Baseline, toàn bộ 3891 mẫu test")
    ax.set_title("Two-stage cRT (r3_ep2) tác động lên recall từng nhãn",
                  fontsize=13, color=INK, loc="left", fontweight="bold", pad=12)
    ax.set_xlim(-12, 42); ax.spines[["top", "right"]].set_visible(False)
    ax.spines["left"].set_color(AXIS); ax.spines["bottom"].set_color(AXIS)
    ax.xaxis.grid(True, color=GRID, lw=0.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=AQUA, label="Cải thiện (>+2đ%)"),
                        Patch(color=GREY, label="Gần như không đổi"),
                        Patch(color=RED, label="Giảm (>-2đ%)")],
              loc="lower right", frameon=False, fontsize=9)
    plt.tight_layout()
    plt.savefig(f"{OUT_DIR}/fig8_twostage_perclass.png", dpi=170, facecolor=SURFACE, bbox_inches="tight")
    plt.close(fig)
    print("saved fig8_twostage_perclass.png")


if __name__ == "__main__":
    fig_imbalance()
    fig_main_results()
    fig_train_loss()
    fig_ablation()
    fig_twostage_perclass()
    print("\nDA SINH XONG cac hinh trong", OUT_DIR)
