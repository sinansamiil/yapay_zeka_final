# -*- coding: utf-8 -*-
"""
Yapay Zeka Final Calisma Rehberi - Yuksek Cozunurluklu Grafik ve Diyagram Ureticisi
Tum gorseller 300 DPI olarak assets/images/ klasorune kaydedilir.
"""

import os
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, FancyArrowPatch
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from scipy.stats import norm

# Global estetik ayarlar
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 1.0,
    "axes.facecolor": "#FFFFFF",
    "figure.facecolor": "#F8FAFC",
    "grid.color": "#E2E8F0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.7,
    "text.color": "#0F172A",
    "axes.labelcolor": "#1E293B",
    "xtick.color": "#334155",
    "ytick.color": "#334155",
})

OUT_DIR = Path(__file__).resolve().parent.parent / "assets" / "images"
OUT_DIR.mkdir(parents=True, exist_ok=True)

NAVY = "#0F172A"
BLUE = "#2563EB"
TEAL = "#0D9488"
AMBER = "#D97706"
CORAL = "#DC2626"
PURPLE = "#7C3AED"
SLATE = "#475569"
LIGHT_BG = "#F1F5F9"


def save(fig, name):
    path = OUT_DIR / name
    fig.savefig(path, dpi=220, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved: {path.name}")


# =============================================================================
# 01. DIKW Piramidi + NOIR Olcekleri + Aykiri Deger (IQR Boxplot)
# =============================================================================
def fig01_dikw_ve_veri():
    fig = plt.figure(figsize=(15, 6.2))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.15, 1.05, 1.1], wspace=0.28)

    # Panel A: DIKW Piramidi
    ax = fig.add_subplot(gs[0])
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("A. DIKW Bilgi Hiyerarşisi", fontsize=12.5, fontweight="bold", pad=10, color=NAVY)

    levels = [
        ("VERİ (Data)", "Ham, işlenmemiş gerçekler\nÖrn: 38.7, 140/90", "#DBEAFE", "#1D4ED8", 0.4, 2.4, 9.4, 7.9),
        ("ENFORMASYON", "Bağlam kazanmış veri\nÖrn: Hasta ateşi 38.7°C", "#CCFBF1", "#0F766E", 2.6, 4.6, 7.6, 6.1),
        ("BİLGİ (Knowledge)", "Örüntü & kurallar\nÖrn: >38°C = enfeksiyon", "#FEF3C7", "#B45309", 4.8, 6.8, 5.8, 4.3),
        ("BİLGELİK", "Stratejik karar & eylem\nÖrn: Antibiyotik protokolü", "#EDE9FE", "#6D28D9", 7.0, 9.2, 4.0, 1.4),
    ]
    for title, desc, fc, ec, y0, y1, w0, w1 in levels:
        poly = Polygon([
            (5 - w0 / 2, y0), (5 + w0 / 2, y0),
            (5 + w1 / 2, y1), (5 - w1 / 2, y1)
        ], closed=True, facecolor=fc, edgecolor=ec, linewidth=2)
        ax.add_patch(poly)
        ax.text(5, (y0 + y1) / 2 + 0.36, title, ha="center", va="center", fontsize=8.8, fontweight="bold", color=ec)
        ax.text(5, (y0 + y1) / 2 - 0.34, desc, ha="center", va="center", fontsize=7.2, color=NAVY)

    ax.annotate("", xy=(0.4, 9.0), xytext=(0.4, 0.7), arrowprops=dict(arrowstyle="->", lw=2, color=SLATE))
    ax.text(0.15, 4.85, "Anlam & Değer Artışı", rotation=90, ha="center", va="center", fontsize=8.5, fontweight="bold", color=SLATE)

    # Panel B: Veri Olcek Turleri (NOIR)
    ax2 = fig.add_subplot(gs[1])
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.axis("off")
    ax2.set_title("B. Veri Ölçek Türleri (NOIR)", fontsize=12.5, fontweight="bold", pad=10, color=NAVY)

    noir = [
        ("1. NOMİNAL (Sınıflama)", "Sadece etiket, sıralama yok\nÖrn: Kan grubu, şehir | İşlem: =, ≠, Mod", "#EFF6FF", BLUE, 7.6),
        ("2. ORDİNAL (Sıralama)", "Sıralı, fark ölçülmez\nÖrn: Eğitim düzeyi, Likert | İşlem: <, >, Medyan", "#F0FDFA", TEAL, 5.2),
        ("3. İNTERVAL (Aralık)", "Eşit aralık, mutlak 0 YOK\nÖrn: Sıcaklık (°C), tarih | İşlem: +, -, Ort.", "#FFFBEB", AMBER, 2.8),
        ("4. RATİO (Oran)", "Mutlak sıfır VAR, oranlanır\nÖrn: Yaş, maaş, boy | İşlem: ×, ÷, Tüm istatistik", "#F5F3FF", PURPLE, 0.4),
    ]
    for title, desc, fc, ec, y in noir:
        box = FancyBboxPatch((0.3, y), 9.4, 1.95, boxstyle="round,pad=0.15,rounding_size=0.25", facecolor=fc, edgecolor=ec, linewidth=1.8)
        ax2.add_patch(box)
        ax2.text(0.65, y + 1.38, title, fontsize=9.5, fontweight="bold", color=ec, va="center")
        ax2.text(0.65, y + 0.58, desc, fontsize=8.0, color=NAVY, va="center")

    # Panel C: IQR ve Aykiri Deger Tespiti + Z-score
    ax3 = fig.add_subplot(gs[2])
    rng = np.random.default_rng(42)
    normal_data = rng.normal(50, 8, 120)
    outliers = np.array([15, 19, 82, 88, 93])
    data = np.concatenate([normal_data, outliers])
    q1, med, q3 = np.percentile(data, [25, 50, 75])
    iqr = q3 - q1
    low_f, high_f = q1 - 1.5 * iqr, q3 + 1.5 * iqr

    bp = ax3.boxplot(data, orientation="vertical", widths=0.38, patch_artist=True,
                     boxprops=dict(facecolor="#DBEAFE", color=BLUE, linewidth=1.8),
                     medianprops=dict(color=CORAL, linewidth=2.5),
                     whiskerprops=dict(color=NAVY, linewidth=1.5),
                     capprops=dict(color=NAVY, linewidth=1.5),
                     flierprops=dict(marker="o", markerfacecolor=CORAL, markeredgecolor=NAVY, markersize=7))
    ax3.axhline(high_f, color=AMBER, linestyle="--", linewidth=1.4, label=f"Üst Sınır = Q3+1.5·IQR ({high_f:.1f})")
    ax3.axhline(low_f, color=TEAL, linestyle="--", linewidth=1.4, label=f"Alt Sınır = Q1-1.5·IQR ({low_f:.1f})")
    ax3.annotate(f"Q3 = {q3:.1f}", xy=(1.2, q3), xytext=(1.32, q3 + 2), fontsize=8.5, fontweight="bold", color=BLUE)
    ax3.annotate(f"Medyan = {med:.1f}", xy=(1.2, med), xytext=(1.32, med - 1), fontsize=8.5, fontweight="bold", color=CORAL)
    ax3.annotate(f"Q1 = {q1:.1f}", xy=(1.2, q1), xytext=(1.32, q1 - 4), fontsize=8.5, fontweight="bold", color=BLUE)
    ax3.annotate("Aykırı Değerler\n(Outliers)", xy=(1.0, 88), xytext=(1.28, 84),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.4), fontsize=8.5, fontweight="bold", color=CORAL)
    ax3.set_xlim(0.55, 1.85)
    ax3.set_xticks([1])
    ax3.set_xticklabels(["Örnek Öznitelik Dağılımı"])
    ax3.set_ylabel("Ölçüm Değeri")
    ax3.set_title("C. IQR Yöntemi ile Aykırı Değer Tespiti", fontsize=12.5, fontweight="bold", pad=10, color=NAVY)
    ax3.legend(loc="lower right", fontsize=7.6, framealpha=0.95)
    ax3.grid(True, axis="y")

    fig.suptitle("Veri Bilimi Temelleri: Bilgi Hiyerarşisi, Ölçek Türleri ve Aykırı Değer Analizi",
                 fontsize=14.5, fontweight="bold", color=NAVY, y=1.02)
    save(fig, "01_dikw_ve_veri_olcekleri.png")


# =============================================================================
# 02. 9 Uzaklik Metrigi Geometrisi ve Boyut Laneti (Curse of Dimensionality)
# =============================================================================
def fig02_uzaklik_metrikleri():
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.2))

    # Panel A: Minkowski birim cemberleri p = 0.5, 1, 2, inf
    ax = axes[0]
    theta = np.linspace(0, 2 * np.pi, 1000)
    styles = [
        (0.5, "p = 0.5 (Kesirli Norm)", PURPLE, ":"),
        (1.0, "p = 1 (Manhattan / L₁)", TEAL, "--"),
        (2.0, "p = 2 (Öklid / L₂)", BLUE, "-"),
        (np.inf, "p = ∞ (Chebyshev / L∞)", CORAL, "-."),
    ]
    for p, lbl, col, ls in styles:
        if np.isinf(p):
            r = 1.0 / np.maximum(np.abs(np.cos(theta)), np.abs(np.sin(theta)))
        else:
            r = (np.abs(np.cos(theta)) ** p + np.abs(np.sin(theta)) ** p) ** (-1.0 / p)
        ax.plot(r * np.cos(theta), r * np.sin(theta), label=lbl, color=col, linestyle=ls, linewidth=2.3)

    ax.axhline(0, color="#94A3B8", lw=0.8)
    ax.axvline(0, color="#94A3B8", lw=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(-1.25, 1.25)
    ax.set_ylim(-1.25, 1.25)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_title("A. Minkowski Birim Çemberleri (d(0,x)=1)", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.legend(loc="lower center", fontsize=8.0, framealpha=0.95)
    ax.grid(True)

    # Panel B: Oklid vs Kosinus Benzerligi (Vektor Yon vs Buyukluk)
    ax2 = axes[1]
    vA = np.array([1.2, 2.4])
    vB = np.array([3.6, 7.2])  # Ayni yon, 3x uzun
    vC = np.array([2.3, 1.1])  # Yakin Oklid ama farkli aci

    for v, name, col in [(vA, "A (1.2, 2.4)", BLUE), (vB, "B (3.6, 7.2)\n(3×A, aynı yön)", TEAL), (vC, "C (2.3, 1.1)", CORAL)]:
        ax2.annotate("", xy=v, xytext=(0, 0), arrowprops=dict(arrowstyle="->,head_width=0.35,head_length=0.45", lw=2.5, color=col))
        offset = (0.15, 0.25) if name.startswith("A") else ((-1.9, -0.7) if name.startswith("B") else (0.15, -0.35))
        ax2.text(v[0] + offset[0], v[1] + offset[1], name, fontsize=8.5, fontweight="bold", color=col)

    # Oklid kesikli cizgiler
    ax2.plot([vA[0], vC[0]], [vA[1], vC[1]], "--", color=AMBER, lw=1.6)
    ax2.text(1.9, 2.0, f"Öklid(A,C)={np.linalg.norm(vA-vC):.2f}\n(Daha yakın!)", fontsize=7.8, color=AMBER, fontweight="bold")
    ax2.plot([vA[0], vB[0]], [vA[1], vB[1]], ":", color=SLATE, lw=1.5)
    ax2.text(0.25, 5.2, "Cos(A,B) = 1.00 (θ=0°)\nÖklid(A,B) = 5.37 (Uzak!)\n\nCos(A,C) = 0.78 (θ=39°)",
             fontsize=8.2, bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8FAFC", edgecolor=SLATE))
    ax2.set_xlim(0, 4.8)
    ax2.set_ylim(0, 8.2)
    ax2.set_xlabel("Kelime 1 Frekansı")
    ax2.set_ylabel("Kelime 2 Frekansı")
    ax2.set_title("B. Öklid Uzaklığı vs Kosinüs Benzerliği", fontsize=11.5, fontweight="bold", color=NAVY)
    ax2.grid(True)

    # Panel C: Boyut Laneti - Mesafe Konsantrasyonu (Aggarwal, Hinneburg & Keim)
    ax3 = axes[2]
    rng = np.random.default_rng(7)
    dims = [5, 10, 20, 50, 100, 250, 500]
    ratios_l2, ratios_l1, ratios_l05 = [], [], []
    n_pts = 500
    for d in dims:
        r2_list, r1_list, r05_list = [], [], []
        for _ in range(25):
            X = rng.uniform(0, 1, size=(n_pts, d))
            q = rng.uniform(0, 1, size=(1, d))
            diff = np.abs(X - q)
            d_l2 = np.sqrt(np.sum(diff ** 2, axis=1))
            d_l1 = np.sum(diff, axis=1)
            d_l05 = (np.sum(np.sqrt(diff), axis=1)) ** 2
            r2_list.append((d_l2.max() - d_l2.min()) / d_l2.min())
            r1_list.append((d_l1.max() - d_l1.min()) / d_l1.min())
            r05_list.append((d_l05.max() - d_l05.min()) / d_l05.min())
        ratios_l2.append(np.mean(r2_list))
        ratios_l1.append(np.mean(r1_list))
        ratios_l05.append(np.mean(r05_list))

    ax3.plot(dims, ratios_l05, "s-", color=PURPLE, lw=2.3, label="Kesirli L₀.₅ (En dirençli)")
    ax3.plot(dims, ratios_l1, "o-", color=TEAL, lw=2.3, label="Manhattan L₁")
    ax3.plot(dims, ratios_l2, "^-", color=CORAL, lw=2.3, label="Öklid L₂ (En hızlı çöker)")
    ax3.set_xscale("log")
    ax3.set_yscale("log")
    ax3.set_xlabel("Boyut Sayısı (d) [Log Ölçek]")
    ax3.set_ylabel("Göreli Kontrast: (Dmax - Dmin) / Dmin [Log]")
    ax3.set_title("C. Boyut Laneti: Mesafe Konsantrasyonu", fontsize=11.5, fontweight="bold", color=NAVY)
    ax3.legend(fontsize=8.2, framealpha=0.95)
    ax3.grid(True, which="both", alpha=0.6)

    fig.suptitle("Uzaklık Metriklerinin Geometrisi ve Yüksek Boyutta Davranış (Maarten Grootendorst & Aggarwal et al.)",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.03)
    plt.tight_layout()
    save(fig, "02_uzaklik_metrikleri_geometrisi.png")


# =============================================================================
# 03. Yapay Zeka Hiyerarsisi ve Tarihce (1950 - 2026)
# =============================================================================
def fig03_yz_hiyerarsi_tarihce():
    fig = plt.figure(figsize=(15.5, 6.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.0, 1.35], wspace=0.22)

    # Panel A: Ic ice YZ -> ML -> DL -> GenAI
    ax = fig.add_subplot(gs[0])
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("A. Yapay Zekâ Alt Alanlar Hiyerarşisi", fontsize=12.5, fontweight="bold", color=NAVY)

    circles = [
        ((0, 0), 1.0, "#DBEAFE", BLUE, "YAPAY ZEKÂ (AI)", "Kural tabanlı, arama, uzman sistemler,\nbulanık mantık, genetik algoritmalar", 0.72),
        ((0, -0.14), 0.76, "#CCFBF1", TEAL, "MAKİNE ÖĞRENMESİ (ML)", "Karar ağaçları, SVM, KNN, RF,\nNaive Bayes, K-Means, PCA/LDA", 0.36),
        ((0, -0.30), 0.50, "#FEF3C7", AMBER, "DERİN ÖĞRENME (DL)", "Çok katmanlı YSA, CNN, RNN/LSTM", -0.05),
        ((0, -0.46), 0.26, "#EDE9FE", PURPLE, "ÜRETKEN YZ\n(GenAI / LLM)", "Transformer, GAN,\nDiffusion", -0.46),
    ]
    for (cx, cy), r, fc, ec, title, sub, ty in circles:
        c = Circle((cx, cy), r, facecolor=fc, edgecolor=ec, linewidth=2.2)
        ax.add_patch(c)
        if "ÜRETKEN" in title:
            ax.text(cx, cy + 0.05, title, ha="center", va="center", fontsize=8.3, fontweight="bold", color=ec)
            ax.text(cx, cy - 0.13, sub, ha="center", va="center", fontsize=6.9, color=NAVY)
        else:
            ax.text(cx, ty + 0.06, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=ec)
            ax.text(cx, ty - 0.09, sub, ha="center", va="center", fontsize=7.3, color=NAVY)

    # Panel B: Yapay Zeka Tarihcesi & AI Kislari
    ax2 = fig.add_subplot(gs[1])
    years = [1950, 1956, 1965, 1974, 1980, 1987, 1997, 2012, 2017, 2022, 2026]
    momentum = [22, 42, 52, 18, 60, 20, 62, 78, 86, 95, 100]
    ax2.fill_between(years, 0, momentum, color="#DBEAFE", alpha=0.55)
    ax2.plot(years, momentum, "o-", color=BLUE, lw=2.5, markersize=7)

    # AI Kislari golgelendirme
    ax2.axvspan(1973, 1980, color="#FEE2E2", alpha=0.65, label="1. Yapay Zekâ Kışı (1974–1980)")
    ax2.axvspan(1987, 1993, color="#FECACA", alpha=0.65, label="2. Yapay Zekâ Kışı (1987–1993)")

    milestones = [
        (1950, 22, "1950\nTuring Testi", (0, 16)),
        (1956, 42, "1956\nDartmouth\n(AI terimi)", (0, 16)),
        (1965, 52, "1965\nZadeh: Bulanık\nMantık & DENDRAL", (-1, 15)),
        (1974, 18, "1974\n1. AI Kışı\n(Lighthill)", (0, -16)),
        (1980, 60, "1980\nUzman Sistemler\n(MYCIN, XCON)", (0, 15)),
        (1987, 20, "1987\n2. AI Kışı\n(LISP çöküşü)", (0, -16)),
        (1997, 62, "1997\nDeep Blue\nKasparov'u yendi", (-1, 14)),
        (2012, 78, "2012\nAlexNet\n(Derin Öğrenme)", (-4, 15)),
        (2017, 86, "2017\nTransformer\n(Attention)", (-7, -26)),
        (2022, 95, "2022+\nLLM & Üretken YZ\n(ChatGPT, Ajanlar)", (-1, -43)),
    ]
    for yr, val, txt, (dx, dy) in milestones:
        ax2.annotate(txt, xy=(yr, val), xytext=(yr + dx, val + dy),
                     fontsize=7.3, fontweight="bold", color=NAVY, ha="center",
                     arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.9),
                     bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor="#CBD5E1", alpha=0.92))

    ax2.set_xlim(1946, 2029)
    ax2.set_ylim(-5, 114)
    ax2.set_xlabel("Yıl")
    ax2.set_ylabel("Araştırma / Yatırım İvmesi (Temsili)")
    ax2.set_title("B. Yapay Zekânın Tarihsel Evrimi ve AI Kışları", fontsize=12.5, fontweight="bold", color=NAVY)
    ax2.legend(loc="lower right", fontsize=8.3, framealpha=0.95)
    ax2.grid(True)

    fig.suptitle("Yapay Zekâya Giriş: Kavramsal Kapsam ve Tarihsel Kırılım Noktaları",
                 fontsize=14, fontweight="bold", color=NAVY, y=1.01)
    save(fig, "03_yapay_zeka_tarihce_ve_hiyerarsi.png")


# =============================================================================
# 04. Bias-Variance Dengesi, Overfitting & ROC-AUC
# =============================================================================
def fig04_bias_variance_roc():
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.0))

    # Panel A: Bias-Variance & Total Error
    ax = axes[0]
    x = np.linspace(0.5, 10, 300)
    bias2 = 3.2 * np.exp(-0.55 * x) + 0.12
    variance = 0.03 * np.exp(0.46 * x) + 0.08
    irreducible = np.full_like(x, 0.35)
    total = bias2 + variance + irreducible
    opt_idx = np.argmin(total)
    opt_x = x[opt_idx]

    ax.plot(x, bias2, "--", color=BLUE, lw=2.2, label="Yanlılık² (Bias²)")
    ax.plot(x, variance, "-.", color=CORAL, lw=2.2, label="Varyans (Variance)")
    ax.plot(x, total, "-", color=NAVY, lw=2.8, label="Toplam Test Hatası")
    ax.axhline(0.35, color=SLATE, ls=":", lw=1.4, label="İndirgenemez Hata (σ²)")
    ax.axvline(opt_x, color=TEAL, ls="--", lw=1.8)
    ax.scatter([opt_x], [total[opt_idx]], color=TEAL, s=80, zorder=5)
    ax.annotate("Optimum Karmaşıklık", xy=(opt_x, total[opt_idx]), xytext=(opt_x - 1.3, total[opt_idx] + 1.05),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.5), fontsize=8.4, fontweight="bold", color=TEAL)
    ax.text(1.85, 2.35, "Yetersiz Öğrenme\n(Underfitting)\nYüksek Bias", fontsize=8.0, ha="center",
            bbox=dict(boxstyle="round", facecolor="#EFF6FF", edgecolor=BLUE))
    ax.text(8.15, 2.35, "Aşırı Öğrenme\n(Overfitting)\nYüksek Varyans", fontsize=8.0, ha="center",
            bbox=dict(boxstyle="round", facecolor="#FEF2F2", edgecolor=CORAL))
    ax.set_ylim(0, 4.95)
    ax.set_xlabel("Model Karmaşıklığı (Ağaç derinliği, derece, parametre)")
    ax.set_ylabel("Hata (MSE / Kayıp)")
    ax.set_title("A. Bias–Variance Ödünleşimi", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.legend(loc="upper center", ncol=2, fontsize=7.4, framealpha=0.95)
    ax.grid(True)

    # Panel B: Confusion Matrix Heatmap
    ax2 = axes[1]
    cm = np.array([[85, 5], [10, 100]])
    ax2.imshow(cm, cmap="Blues", vmin=0, vmax=120)
    labels = [
        ["TP = 85\n(Doğru Pozitif)", "FN = 5\n(Tip II Hata)"],
        ["FP = 10\n(Tip I Hata)", "TN = 100\n(Doğru Negatif)"]
    ]
    for i in range(2):
        for j in range(2):
            col = "white" if cm[i, j] > 70 else NAVY
            ax2.text(j, i, labels[i][j], ha="center", va="center", fontsize=9.5, fontweight="bold", color=col)
    ax2.set_xticks([0, 1])
    ax2.set_yticks([0, 1])
    ax2.set_xticklabels(["Tahmin: Pozitif (1)", "Tahmin: Negatif (0)"])
    ax2.set_yticklabels(["Gerçek: Pozitif (1)", "Gerçek: Negatif (0)"])
    ax2.set_title("B. Karmaşıklık Matrisi (Acc=%92.5, F1=%91.9)", fontsize=11.2, fontweight="bold", color=NAVY)

    # Panel C: ROC-AUC Egrileri
    ax3 = axes[2]
    fpr = np.linspace(0, 1, 200)
    tpr_exc = 1 - (1 - fpr) ** 5.5
    tpr_good = 1 - (1 - fpr) ** 2.3
    ax3.plot(fpr, tpr_exc, color=TEAL, lw=2.5, label="Güçlü Model (AUC ≈ 0.92)")
    ax3.fill_between(fpr, tpr_exc, alpha=0.14, color=TEAL)
    ax3.plot(fpr, tpr_good, color=BLUE, lw=2.2, label="Orta Model (AUC ≈ 0.78)")
    ax3.plot([0, 1], [0, 1], "--", color=CORAL, lw=1.8, label="Rastgele Tahmin (AUC = 0.50)")
    ax3.set_xlabel("Yanlış Pozitif Oranı (FPR = FP / (FP+TN))")
    ax3.set_ylabel("Doğru Pozitif Oranı (TPR / Recall)")
    ax3.set_title("C. ROC Eğrisi ve AUC Karşılaştırması", fontsize=11.5, fontweight="bold", color=NAVY)
    ax3.legend(loc="lower right", fontsize=8.2, framealpha=0.95)
    ax3.grid(True)

    fig.suptitle("Model Değerlendirme: Genelleme Hatası, Karmaşıklık Matrisi ve ROC–AUC Analizi",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.03)
    plt.tight_layout()
    save(fig, "04_bias_variance_ve_overfitting.png")


# =============================================================================
# 05. Karar Agaclari: Entropi vs Gini & Bilgi Kazanci (Tenis Ornegi)
# =============================================================================
def fig05_karar_agaci_entropi():
    fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.2))

    # Panel A: Entropi vs Gini vs Siniflandirma Hatasi
    ax = axes[0]
    p = np.linspace(0.001, 0.999, 400)
    ent = -(p * np.log2(p) + (1 - p) * np.log2(1 - p))
    gini = 2 * p * (1 - p)
    err = 1 - np.maximum(p, 1 - p)

    ax.plot(p, ent, color=BLUE, lw=2.6, label="Entropi: H(p) = -p·log₂p - (1-p)·log₂(1-p)")
    ax.plot(p, gini, color=TEAL, lw=2.6, label="Gini İndeksi: 1 - p² - (1-p)² = 2p(1-p)")
    ax.plot(p, 2 * gini, "--", color=TEAL, lw=1.5, alpha=0.7, label="Ölçekli Gini (2 × Gini)")
    ax.plot(p, err, "-.", color=CORAL, lw=2.2, label="Sınıflandırma Hatası: 1 - max(p, 1-p)")
    ax.axvline(0.5, color=SLATE, ls=":", lw=1.2)
    ax.annotate("Maksimum Belirsizlik\n(p = 0.5 → H = 1.0, Gini = 0.5)",
                xy=(0.5, 1.0), xytext=(0.55, 0.85),
                arrowprops=dict(arrowstyle="->", color=NAVY), fontsize=8.3, fontweight="bold")
    ax.set_xlabel("Pozitif Sınıf Olasılığı (p)")
    ax.set_ylabel("Safsızlık / Belirsizlik Ölçütü")
    ax.set_title("A. Karar Ağacı Bölünme Kriterleri (İkili Sınıf)", fontsize=12, fontweight="bold", color=NAVY)
    ax.legend(loc="lower center", fontsize=8.0, framealpha=0.95)
    ax.grid(True)

    # Panel B: ML 00 Tenis Oynama Veri Seti Bilgi Kazanclari (14 gun: 9 Evet, 5 Hayir)
    ax2 = axes[1]
    attrs = ["Hava Durumu\n(KÖK DÜĞÜM)", "Nem\n(Humidity)", "Rüzgâr\n(Wind)", "Sıcaklık\n(Temp)"]
    gains = [0.246, 0.151, 0.048, 0.029]
    colors = [TEAL, BLUE, AMBER, SLATE]
    bars = ax2.barh(attrs[::-1], gains[::-1], color=colors[::-1], edgecolor=NAVY, linewidth=1.1, height=0.55)
    for bar, g in zip(bars, gains[::-1]):
        ax2.text(g + 0.006, bar.get_y() + bar.get_height() / 2, f"IG = {g:.3f} bit",
                 va="center", fontsize=9.5, fontweight="bold", color=NAVY)
    ax2.set_xlim(0, 0.32)
    ax2.set_xlabel("Bilgi Kazancı (Information Gain - bit)")
    ax2.set_title("B. Ders Notu Tenis Örneği: H(S)=0.940 bit → Kök Seçimi", fontsize=11.5, fontweight="bold", color=NAVY)
    ax2.text(0.145, 0.12, "En yüksek Bilgi Kazancı\n'Hava Durumu' (0.246) olduğu için\nağacın kök düğümü seçilir!",
             fontsize=8.4, bbox=dict(boxstyle="round,pad=0.35", facecolor="#F0FDFA", edgecolor=TEAL))
    ax2.grid(True, axis="x")

    fig.suptitle("Karar Ağaçları (ID3 / C4.5 / CART): Safsızlık Fonksiyonları ve Bilgi Kazancı Analizi",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.02)
    plt.tight_layout()
    save(fig, "05_karar_agaci_ve_entropi.png")


# =============================================================================
# 06. SVM Maksimum Marjin & Kernel Trick (2D -> 3D)
# =============================================================================
def fig06_svm_kernel():
    fig = plt.figure(figsize=(15.0, 5.5))

    # Panel A: Maksimum Marjin & Destek Vektorleri
    ax = fig.add_subplot(1, 2, 1)
    rng = np.random.default_rng(12)
    c1 = np.array([[1.2, 3.6], [1.8, 4.2], [2.0, 3.0], [1.0, 2.8], [2.4, 4.0], [1.5, 4.7], [2.5, 3.5]])
    c2 = np.array([[4.0, 2.0], [4.5, 1.5], [5.0, 2.5], [4.2, 1.0], [5.4, 1.8], [3.8, 1.2], [4.8, 2.8]])
    # Hiperduzlem: x - y = 0.5 -> y = x - 0.5; destekler: y = x + 1.0 (c1: (2.0,3.0),(2.5,3.5)) ve y = x - 2.0 (c2: (4.0,2.0),(4.8,2.8))
    xs = np.linspace(0.4, 5.8, 100)
    ax.plot(xs, xs - 0.5, color=NAVY, lw=2.6, label="Optimum Hiperdüzlem: w·x + b = 0")
    ax.plot(xs, xs + 1.0, "--", color=BLUE, lw=1.7, label="Pozitif Sınır: w·x + b = +1")
    ax.plot(xs, xs - 2.0, "--", color=CORAL, lw=1.7, label="Negatif Sınır: w·x + b = -1")
    ax.fill_between(xs, xs - 2.0, xs + 1.0, color="#E2E8F0", alpha=0.45, label="Marjin (Genişlik = 2 / ||w||)")

    ax.scatter(c1[:, 0], c1[:, 1], color=BLUE, s=65, edgecolor=NAVY, label="Sınıf +1")
    ax.scatter(c2[:, 0], c2[:, 1], color=CORAL, s=65, marker="s", edgecolor=NAVY, label="Sınıf -1")

    # Destek vektorlerini vurgula
    sv = np.array([[2.0, 3.0], [2.5, 3.5], [4.0, 2.0], [4.8, 2.8]])
    ax.scatter(sv[:, 0], sv[:, 1], s=210, facecolors="none", edgecolors=AMBER, linewidths=2.5, label="Destek Vektörleri (SV)")

    # Marjin oku
    ax.annotate("", xy=(3.0, 4.0), xytext=(4.5, 2.5), arrowprops=dict(arrowstyle="<->", color=TEAL, lw=2.4))
    ax.text(3.85, 3.55, "Maksimum\nMarjin\n2 / ||w||", fontsize=8.8, fontweight="bold", color=TEAL, ha="center")

    ax.set_xlim(0.5, 5.8)
    ax.set_ylim(0.5, 5.5)
    ax.set_xlabel("x₁")
    ax.set_ylabel("x₂")
    ax.set_title("A. Doğrusal SVM: Maksimum Marjin ve Destek Vektörleri", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.legend(loc="upper left", fontsize=7.2, framealpha=0.95)
    ax.grid(True)

    # Panel B: 3D Kernel Trick (x1, x2) -> (x1, x2, x1^2 + x2^2)
    ax2 = fig.add_subplot(1, 2, 2, projection="3d")
    r_in = rng.uniform(0.1, 0.7, 45)
    t_in = rng.uniform(0, 2 * np.pi, 45)
    xi, yi = r_in * np.cos(t_in), r_in * np.sin(t_in)
    zi = xi ** 2 + yi ** 2

    r_out = rng.uniform(1.15, 1.65, 55)
    t_out = rng.uniform(0, 2 * np.pi, 55)
    xo, yo = r_out * np.cos(t_out), r_out * np.sin(t_out)
    zo = xo ** 2 + yo ** 2

    ax2.scatter(xi, yi, zi, color=BLUE, s=38, label="İç Halka (+1)")
    ax2.scatter(xo, yo, zo, color=CORAL, marker="^", s=38, label="Dış Halka (-1)")

    gx, gy = np.meshgrid(np.linspace(-1.7, 1.7, 10), np.linspace(-1.7, 1.7, 10))
    gz = np.full_like(gx, 0.92)
    ax2.plot_surface(gx, gy, gz, alpha=0.28, color=TEAL)
    ax2.set_xlabel("x₁")
    ax2.set_ylabel("x₂")
    ax2.set_zlabel("z = x₁² + x₂²")
    ax2.set_title("B. Çekirdek Hilesi (Kernel Trick): 2D → 3D Doğrusal Ayrım", fontsize=11.5, fontweight="bold", color=NAVY)
    ax2.view_init(elev=18, azim=35)
    ax2.legend(loc="upper right", fontsize=8.5)

    fig.suptitle("Destek Vektör Makineleri (SVM): Geometrik Optimizasyon ve Doğrusal Olmayan Çekirdek Dönüşümü",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.01)
    plt.tight_layout()
    save(fig, "06_svm_marjin_ve_kernel_trick.png")


# =============================================================================
# 07. KNN (k secimi), K-Means Kumeleme & PCA vs LDA
# =============================================================================
def fig07_knn_kmeans_pca_lda():
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.0))
    rng = np.random.default_rng(21)

    # Panel A: KNN k=1 vs k=5 sorgu ornegi
    ax = axes[0]
    g1 = rng.normal([2.2, 2.4], 0.75, (14, 2))
    g2 = rng.normal([4.3, 3.8], 0.75, (14, 2))
    # Sorguya cok yakin tek bir aykiri g2 noktasi koy
    g2_extra = np.array([[3.1, 2.95]])
    g2 = np.vstack([g2, g2_extra])
    q = np.array([2.95, 2.85])

    ax.scatter(g1[:, 0], g1[:, 1], color=BLUE, s=55, edgecolor=NAVY, label="Sınıf A")
    ax.scatter(g2[:, 0], g2[:, 1], color=CORAL, marker="s", s=55, edgecolor=NAVY, label="Sınıf B")
    ax.scatter(q[0], q[1], color=AMBER, marker="*", s=240, edgecolor=NAVY, zorder=6, label="Yeni Sorgu (x_q)")

    # k=1 ve k=5 cemberleri
    all_pts = np.vstack([g1, g2])
    dists = np.sort(np.linalg.norm(all_pts - q, axis=1))
    c_k1 = Circle(q, dists[0] + 0.08, fill=False, edgecolor=CORAL, linestyle="--", lw=2.0, label="k=1 → B (Gürültüye duyarlı!)")
    c_k5 = Circle(q, dists[4] + 0.08, fill=False, edgecolor=TEAL, linestyle="-", lw=2.2, label="k=5 → A (4A vs 1B, kararlı)")
    ax.add_patch(c_k1)
    ax.add_patch(c_k5)
    ax.set_aspect("equal")
    ax.set_xlim(0.5, 6.2)
    ax.set_ylim(0.5, 5.8)
    ax.set_xlabel("x₁ (Ölçeklenmiş)")
    ax.set_ylabel("x₂ (Ölçeklenmiş)")
    ax.set_title("A. KNN: k Seçiminin Karara Etkisi", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.legend(loc="lower right", fontsize=7.5, framealpha=0.95)
    ax.grid(True)

    # Panel B: K-Means Kumeleme (k=3) & Voronoi
    ax2 = axes[1]
    k1 = rng.normal([1.5, 1.8], 0.45, (22, 2))
    k2 = rng.normal([4.5, 2.0], 0.5, (22, 2))
    k3 = rng.normal([3.0, 4.6], 0.48, (22, 2))
    centers = np.array([k1.mean(axis=0), k2.mean(axis=0), k3.mean(axis=0)])

    # Karar bolgeleri
    gx, gy = np.meshgrid(np.linspace(0, 6.2, 220), np.linspace(0, 6.2, 220))
    grid = np.c_[gx.ravel(), gy.ravel()]
    assign = np.argmin(np.linalg.norm(grid[:, None, :] - centers[None, :, :], axis=2), axis=1).reshape(gx.shape)
    ax2.contourf(gx, gy, assign, levels=[-0.5, 0.5, 1.5, 2.5], colors=["#DBEAFE", "#FEE2E2", "#CCFBF1"], alpha=0.55)
    ax2.contour(gx, gy, assign, levels=[0.5, 1.5], colors=[SLATE], linestyles="--", linewidths=1.2)

    for pts, col, lbl in [(k1, BLUE, "Küme 1"), (k2, CORAL, "Küme 2"), (k3, TEAL, "Küme 3")]:
        ax2.scatter(pts[:, 0], pts[:, 1], color=col, s=38, edgecolor=NAVY, label=lbl)
    ax2.scatter(centers[:, 0], centers[:, 1], color=AMBER, marker="X", s=190, edgecolor=NAVY, zorder=6, label="Merkezler (μ₁,μ₂,μ₃)")
    ax2.set_xlim(0, 6.2)
    ax2.set_ylim(0, 6.2)
    ax2.set_xlabel("x₁")
    ax2.set_ylabel("x₂")
    ax2.set_title("B. K-Means (k=3) ve Voronoi Bölgeleri", fontsize=11.5, fontweight="bold", color=NAVY)
    ax2.legend(loc="upper right", fontsize=7.6, framealpha=0.95)
    ax2.grid(True)

    # Panel C: PCA vs LDA Ekseni (Banu Diri Slayt 28 mantigi!)
    ax3 = axes[2]
    t = rng.normal(0, 1.4, 35)
    noise = rng.normal(0, 0.22, 35)
    # Iki paralel uzamis sinif -> maks varyans ekseni (PCA) siniflari ust uste bindirir, LDA dik ekseni secer!
    angle = np.deg2rad(55)
    ca, sa = np.cos(angle), np.sin(angle)
    x_a = t * ca - (noise + 0.65) * sa
    y_a = t * sa + (noise + 0.65) * ca
    x_b = t * ca - (noise - 0.65) * sa
    y_b = t * sa + (noise - 0.65) * ca

    ax3.scatter(x_a, y_a, color=BLUE, s=42, edgecolor=NAVY, label="Sınıf 1")
    ax3.scatter(x_b, y_b, color=CORAL, marker="^", s=42, edgecolor=NAVY, label="Sınıf 2")

    # PCA ekseni (maksimum toplam varyans)
    s_line = np.linspace(-2.5, 2.5, 50)
    ax3.plot(s_line * ca, s_line * sa, color=PURPLE, lw=2.5, linestyle="--", label="PCA Ekseni (Maks. Varyans — Denetimsiz)")
    # LDA ekseni (sinif ayrimi maksimum)
    ax3.plot(-s_line * sa * 0.75, s_line * ca * 0.75, color=TEAL, lw=2.8, label="LDA Ekseni (Maks. Sınıf Ayrımı — Denetimli)")

    ax3.set_aspect("equal")
    ax3.set_xlim(-3.2, 3.2)
    ax3.set_ylim(-3.2, 3.2)
    ax3.set_xlabel("x₁")
    ax3.set_ylabel("x₂")
    ax3.set_title("C. Boyut İndirgeme: PCA vs LDA Farkı", fontsize=11.5, fontweight="bold", color=NAVY)
    ax3.legend(loc="lower right", fontsize=7.3, framealpha=0.95)
    ax3.grid(True)

    fig.suptitle("Örnek Tabanlı Öğrenme (KNN), Kümeleme (K-Means) ve Özellik Çıkarımı (PCA vs LDA)",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.03)
    plt.tight_layout()
    save(fig, "07_knn_kmeans_pca_lda.png")


# =============================================================================
# 08. YSA Aktivasyon Fonksiyonlari ve Turevleri (Vanishing Gradient)
# =============================================================================
def fig08_ysa_aktivasyon():
    fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.0))
    z = np.linspace(-5, 5, 400)

    sig = 1 / (1 + np.exp(-z))
    dsig = sig * (1 - sig)
    th = np.tanh(z)
    dth = 1 - th ** 2
    relu = np.maximum(0, z)
    drelu = (z > 0).astype(float)
    lrelu = np.where(z > 0, z, 0.1 * z)
    dlrelu = np.where(z > 0, 1.0, 0.1)

    ax = axes[0]
    ax.plot(z, sig, color=BLUE, lw=2.4, label="Sigmoid: 1/(1+e⁻ᶻ) ∈ (0,1)")
    ax.plot(z, th, color=TEAL, lw=2.4, label="Tanh: tanh(z) ∈ (-1,1)")
    ax.plot(z, np.clip(relu, -1.5, 3.0), color=CORAL, lw=2.4, label="ReLU: max(0, z)")
    ax.plot(z, np.clip(lrelu, -1.5, 3.0), "--", color=AMBER, lw=2.2, label="Leaky ReLU: max(0.1z, z)")
    ax.axhline(0, color="#94A3B8", lw=0.8)
    ax.axvline(0, color="#94A3B8", lw=0.8)
    ax.set_ylim(-1.4, 3.1)
    ax.set_xlabel("Net Giriş (z = w·x + b)")
    ax.set_ylabel("f(z)")
    ax.set_title("A. Temel Aktivasyon Fonksiyonları", fontsize=12, fontweight="bold", color=NAVY)
    ax.legend(loc="upper left", fontsize=8.3, framealpha=0.95)
    ax.grid(True)

    ax2 = axes[1]
    ax2.plot(z, dsig, color=BLUE, lw=2.4, label="Sigmoid'(z) — Maks=0.25 (Kaybolan Gradyan!)")
    ax2.plot(z, dth, color=TEAL, lw=2.4, label="Tanh'(z) — Maks=1.0")
    ax2.plot(z, drelu, color=CORAL, lw=2.4, label="ReLU'(z) — z>0 için 1, z<0 Ölü Nöron (0)")
    ax2.plot(z, dlrelu, "--", color=AMBER, lw=2.2, label="Leaky ReLU'(z) — z<0 için 0.1")
    ax2.annotate("Sigmoid türevi ≤ 0.25:\nÇok katmanda (0.25)ⁿ → 0\n(Vanishing Gradient)",
                 xy=(0, 0.25), xytext=(1.35, 0.42),
                 arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4), fontsize=8.2,
                 bbox=dict(boxstyle="round,pad=0.3", facecolor="#EFF6FF", edgecolor=BLUE))
    ax2.set_ylim(-0.08, 1.18)
    ax2.set_xlabel("Net Giriş (z)")
    ax2.set_ylabel("f'(z)")
    ax2.set_title("B. Aktivasyon Türevleri ve Geri Yayılım (Backprop) Etkisi", fontsize=11.8, fontweight="bold", color=NAVY)
    ax2.legend(loc="upper left", fontsize=8.0, framealpha=0.95)
    ax2.grid(True)

    fig.suptitle("Yapay Sinir Ağları & Derin Öğrenme: Aktivasyon Fonksiyonları ve Gradyan Dinamiği",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.02)
    plt.tight_layout()
    save(fig, "08_ysa_aktivasyon_ve_backprop.png")


# =============================================================================
# 09. Rassal Orman: Hocanin Ders Notundaki Monte Carlo Simulasyonu (ML 00 s.165)
# =============================================================================
def fig09_rassal_orman_monte_carlo():
    rng = np.random.default_rng(2026)
    n_sim = 10000
    # p=0.60 kazanma olasiligi
    # Oyun 1: 100 kez, $1 bahis
    g1 = np.sum(np.where(rng.random((n_sim, 100)) < 0.60, 1, -1), axis=1)
    # Oyun 2: 10 kez, $10 bahis
    g2 = np.sum(np.where(rng.random((n_sim, 10)) < 0.60, 10, -10), axis=1)
    # Oyun 3: 1 kez, $100 bahis
    g3 = np.where(rng.random(n_sim) < 0.60, 100, -100)

    p_win1 = (g1 > 0).mean() * 100
    p_win2 = (g2 > 0).mean() * 100
    p_win3 = (g3 > 0).mean() * 100

    fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.2), gridspec_kw={"width_ratios": [1.45, 1.0]})

    ax = axes[0]
    bins = np.linspace(-105, 105, 43)
    ax.hist(g3, bins=bins, alpha=0.45, color=CORAL, edgecolor=NAVY, label=f"Oyun 3: 1×$100 (Tek Ağaç) — Kâr Şansı %{p_win3:.1f}")
    ax.hist(g2, bins=bins, alpha=0.6, color=AMBER, edgecolor=NAVY, label=f"Oyun 2: 10×$10 (Küçük Orman) — Kâr Şansı %{p_win2:.1f}")
    ax.hist(g1, bins=bins, alpha=0.78, color=BLUE, edgecolor=NAVY, label=f"Oyun 1: 100×$1 (Rassal Orman) — Kâr Şansı %{p_win1:.1f}")
    ax.axvline(20, color=TEAL, ls="--", lw=2.2, label="Beklenen Değer E[X] = +$20 (Üçünde de AYNI!)")
    ax.axvline(0, color=NAVY, ls=":", lw=1.6)
    ax.set_xlabel("Toplam Kazanç / Kayıp ($)")
    ax.set_ylabel("Simülasyon Frekansı (10.000 Deneme)")
    ax.set_title("A. Kalabalıkların Bilgeliği: Aynı Beklenen Değer, Azalan Varyans", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.legend(loc="upper left", fontsize=8.0, framealpha=0.95)
    ax.grid(True)

    # Panel B: Agac Sayisi Arttikca Varyansin Dusmesi (Ensemble Variance Law)
    ax2 = axes[1]
    B = np.arange(1, 101)
    sigma2 = 1.0
    for rho, col, lbl in [(0.0, TEAL, "ρ = 0.0 (Tam Bağımsız: σ²/B)"),
                          (0.15, BLUE, "ρ = 0.15 (Rassal Orman — Özellik Rastgeleliği)"),
                          (0.45, AMBER, "ρ = 0.45 (Sadece Bagging — Yüksek Korelasyon)"),
                          (0.80, CORAL, "ρ = 0.80 (Benzer Ağaçlar — Zayıf Çeşitlilik)")]:
        var_ens = rho * sigma2 + ((1 - rho) / B) * sigma2
        ax2.plot(B, var_ens, color=col, lw=2.3, label=lbl)
    ax2.set_xlabel("Ormandaki Ağaç Sayısı (B)")
    ax2.set_ylabel("Topluluk Tahmin Varyansı: ρσ² + (1-ρ)σ²/B")
    ax2.set_title("B. Ağaçlar Arası Korelasyonun (ρ) Varyansa Etkisi", fontsize=11.5, fontweight="bold", color=NAVY)
    ax2.legend(loc="upper right", fontsize=7.7, framealpha=0.95)
    ax2.grid(True)

    fig.suptitle("Rassal Orman (Random Forest): Bagging + Özellik Rastgeleliği Neden Overfitting'i Azaltır?",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.02)
    plt.tight_layout()
    save(fig, "09_rassal_orman_monte_carlo.png")


# =============================================================================
# 10. Genetik Algoritma Operatorleri (Secim + Caprazlama + Mutasyon Gorseli)
# =============================================================================
def fig10_ga_operatorler():
    fig = plt.figure(figsize=(15.5, 6.4))
    gs = fig.add_gridspec(1, 2, width_ratios=[0.95, 1.4], wspace=0.22)

    # Panel A: Rulet Tekerlegi Secimi (YZM3217 Ornegine benzer pozitif fitness ornegi)
    ax = fig.add_subplot(gs[0])
    labels = ["Kromozom A\n(f=40, %40)", "Kromozom B\n(f=30, %30)", "Kromozom C\n(f=20, %20)", "Kromozom D\n(f=10, %10)"]
    sizes = [40, 30, 20, 10]
    cols = [TEAL, BLUE, AMBER, CORAL]
    wedges, texts = ax.pie(sizes, labels=labels, colors=cols, startangle=90, explode=(0.06, 0.02, 0.02, 0.02),
                           wedgeprops=dict(edgecolor=NAVY, linewidth=1.6), textprops=dict(fontsize=8.8, fontweight="bold"))
    # Merkezde rulet ok
    ax.add_patch(Circle((0, 0), 0.22, facecolor="#FFFFFF", edgecolor=NAVY, linewidth=1.8))
    ax.text(0, 0, "Rulet\nPᵢ = fᵢ/Σf", ha="center", va="center", fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_title("A. Rulet Tekerleği (Fitness-Orantılı) Seçim\n(Büyük dilim = Yüksek seçilme olasılığı)",
                 fontsize=11.5, fontweight="bold", color=NAVY, pad=12)

    # Panel B: Tek Noktali, Iki Noktali Caprazlama & Bit Mutasyonu diyagrami
    ax2 = fig.add_subplot(gs[1])
    ax2.set_xlim(0, 15.6)
    ax2.set_ylim(0, 10.6)
    ax2.axis("off")
    ax2.set_title("B. Genetik Operatörler: Çaprazlama (Crossover) ve Mutasyon (Mutation)",
                  fontsize=11.8, fontweight="bold", color=NAVY, pad=10)

    def draw_chrom(ax_t, x0, y0, bits, colors_list, label):
        if label:
            ax_t.text(x0 - 0.25, y0 + 0.35, label, ha="right", va="center", fontsize=8.4, fontweight="bold", color=NAVY)
        for i, (b, c) in enumerate(zip(bits, colors_list)):
            rect = patches.Rectangle((x0 + i * 0.68, y0), 0.64, 0.68, facecolor=c, edgecolor=NAVY, linewidth=1.2)
            ax_t.add_patch(rect)
            ax_t.text(x0 + i * 0.68 + 0.32, y0 + 0.34, str(b), ha="center", va="center", fontsize=9.2, fontweight="bold", color="white")

    # 1) Tek noktali caprazlama (kesim noktasi 4. bitten sonra)
    ax2.text(0.4, 9.85, "1) Tek Noktalı Çaprazlama (Kesim = 4. gen sonrası)", fontsize=9.6, fontweight="bold", color=BLUE)
    p1 = [1, 0, 1, 1, 0, 0, 1, 0]
    p2 = [0, 1, 0, 0, 1, 1, 0, 1]
    draw_chrom(ax2, 2.3, 8.8, p1, [BLUE]*8, "Ebeveyn 1:")
    draw_chrom(ax2, 2.3, 7.9, p2, [CORAL]*8, "Ebeveyn 2:")
    ax2.plot([2.3 + 4 * 0.68 - 0.02, 2.3 + 4 * 0.68 - 0.02], [7.75, 9.65], color=AMBER, lw=2.8, ls="--")
    ax2.annotate("", xy=(9.4, 8.7), xytext=(8.2, 8.7), arrowprops=dict(arrowstyle="->", lw=2.2, color=NAVY))
    c1 = p1[:4] + p2[4:]
    c2 = p2[:4] + p1[4:]
    draw_chrom(ax2, 9.6, 8.8, c1, [BLUE]*4 + [CORAL]*4, "")
    draw_chrom(ax2, 9.6, 7.9, c2, [CORAL]*4 + [BLUE]*4, "")
    ax2.text(9.6, 9.62, "Çocuk 1 & Çocuk 2 (8 gen tam)", fontsize=8.4, fontweight="bold", color=TEAL)

    # 2) Iki noktali caprazlama (2 ile 6 arasi)
    ax2.text(0.4, 6.85, "2) İki Noktalı Çaprazlama (Gen 3–6 arası takas)", fontsize=9.6, fontweight="bold", color=TEAL)
    draw_chrom(ax2, 2.3, 5.8, p1, [BLUE]*8, "Ebeveyn 1:")
    draw_chrom(ax2, 2.3, 4.9, p2, [CORAL]*8, "Ebeveyn 2:")
    for cut in [2, 6]:
        ax2.plot([2.3 + cut * 0.68 - 0.02, 2.3 + cut * 0.68 - 0.02], [4.75, 6.65], color=AMBER, lw=2.6, ls="--")
    ax2.annotate("", xy=(9.4, 5.7), xytext=(8.2, 5.7), arrowprops=dict(arrowstyle="->", lw=2.2, color=NAVY))
    c3 = p1[:2] + p2[2:6] + p1[6:]
    c4 = p2[:2] + p1[2:6] + p2[6:]
    draw_chrom(ax2, 9.6, 5.8, c3, [BLUE]*2 + [CORAL]*4 + [BLUE]*2, "")
    draw_chrom(ax2, 9.6, 4.9, c4, [CORAL]*2 + [BLUE]*4 + [CORAL]*2, "")
    ax2.text(9.6, 6.62, "Çocuk 1 & Çocuk 2", fontsize=8.4, fontweight="bold", color=TEAL)

    # 3) Bit Cevirme Mutasyonu (Bit-Flip)
    ax2.text(0.4, 3.75, "3) Bit Çevirme Mutasyonu (pₘ düşük: %1–%5; yerel optimumdan kaçış)", fontsize=9.6, fontweight="bold", color=PURPLE)
    before_m = [1, 0, 1, 1, 1, 1, 0, 1]
    after_m  = [1, 0, 0, 1, 1, 1, 0, 1]
    draw_chrom(ax2, 2.3, 2.65, before_m, [BLUE]*2 + [AMBER] + [BLUE]*5, "Önce:")
    ax2.annotate("", xy=(9.4, 3.0), xytext=(8.2, 3.0), arrowprops=dict(arrowstyle="->", lw=2.2, color=PURPLE))
    draw_chrom(ax2, 9.6, 2.65, after_m, [BLUE]*2 + [PURPLE] + [BLUE]*5, "")
    ax2.text(9.6 + 2 * 0.68 + 0.32, 2.42, "3. gen: 1 → 0 (Yeni çeşitlilik!)", ha="center", va="top", fontsize=8.1, fontweight="bold", color=PURPLE)

    # Alt ozet kutusu
    box = FancyBboxPatch((0.35, 0.25), 14.9, 1.3, boxstyle="round,pad=0.15", facecolor="#FFFBEB", edgecolor=AMBER, lw=1.6)
    ax2.add_patch(box)
    ax2.text(7.8, 0.90,
             "SINAV ALTIN KURALI:  Seçim + Çaprazlama → Sömürü (Exploitation: iyi yapı taşlarını birleştirir)\n"
             "Mutasyon → Keşif (Exploration: kaybolan genleri geri getirir, erken yakınsamayı önler)",
             ha="center", va="center", fontsize=8.3, fontweight="bold", color=NAVY)

    fig.suptitle("Genetik Algoritma Temel Operatörleri: Seçim, Çaprazlama ve Mutasyon Mekaniği",
                 fontsize=13.8, fontweight="bold", color=NAVY, y=1.01)
    save(fig, "10_ga_evrim_ve_operatorler.png")


# =============================================================================
# 11. Gercek GA Simulasyonu: Dengeli vs Erken Yakinsama vs Asiri Mutasyon
# =============================================================================
def fig11_ga_yakinsama():
    # Rastrigin benzeri cok tepeli 1D fonksiyon maksimizasyonu: f(x) = 10 + x*sin(3*x) + 3*cos(x) on [0, 10]
    def fitness(x):
        return 12.0 + x * np.sin(2.4 * x) + 2.5 * np.cos(0.9 * x)

    xs_plot = np.linspace(0, 10, 1000)
    ys_plot = fitness(xs_plot)
    g_opt_x = xs_plot[np.argmax(ys_plot)]
    g_opt_y = ys_plot.max()

    def run_ga(pm, pc, pop_size, gens, tour_k, elitism, seed):
        rng = np.random.default_rng(seed)
        # 12-bit ikili kodlama [0, 10]
        bits = 12
        # Tum senaryolari adil gostermek icin baslangic populasyonunu sol bolgeden baslat (x in [0.5, 4.5])
        # Boylece dengeli GA mutasyon+kesifle global tepeye (x≈8.5) evrimlesirken, pm=0 yerel tepeye kilitlenir!
        vals = rng.uniform(0.5, 4.5, size=pop_size)
        ints = np.clip((vals / 10.0 * (2**bits - 1)).astype(int), 0, 2**bits - 1)
        pop = ((ints[:, None] & (1 << np.arange(bits - 1, -1, -1))) > 0).astype(int)

        best_hist, avg_hist, div_hist = [], [], []
        pow2 = 2 ** np.arange(bits - 1, -1, -1)
        for _ in range(gens):
            dec = (pop @ pow2) / (2**bits - 1) * 10.0
            fit = fitness(dec)
            best_hist.append(fit.max())
            avg_hist.append(fit.mean())
            div_hist.append(dec.std())

            new_pop = []
            if elitism:
                new_pop.append(pop[np.argmax(fit)].copy())
            while len(new_pop) < pop_size:
                # Turnuva
                cand1 = rng.choice(pop_size, tour_k, replace=False)
                p1 = pop[cand1[np.argmax(fit[cand1])]]
                cand2 = rng.choice(pop_size, tour_k, replace=False)
                p2 = pop[cand2[np.argmax(fit[cand2])]]
                c1, c2 = p1.copy(), p2.copy()
                if rng.random() < pc:
                    pt = rng.integers(1, bits)
                    c1 = np.concatenate([p1[:pt], p2[pt:]])
                    c2 = np.concatenate([p2[:pt], p1[pt:]])
                for c in (c1, c2):
                    if pm > 0:
                        mask = rng.random(bits) < pm
                        c[mask] = 1 - c[mask]
                    if len(new_pop) < pop_size:
                        new_pop.append(c)
            pop = np.array(new_pop)
        return np.array(best_hist), np.array(avg_hist), np.array(div_hist)

    gens = 70
    b_good, a_good, d_good = run_ga(pm=0.03, pc=0.85, pop_size=32, gens=gens, tour_k=3, elitism=True, seed=10)
    b_prem, a_prem, d_prem = run_ga(pm=0.0,  pc=0.85, pop_size=24, gens=gens, tour_k=8, elitism=True, seed=10)
    b_high, a_high, d_high = run_ga(pm=0.35, pc=0.85, pop_size=32, gens=gens, tour_k=2, elitism=False, seed=10)

    fig, axes = plt.subplots(1, 3, figsize=(15.5, 5.0))

    # Panel A: Cok Tepeli Arama Uzayi
    ax = axes[0]
    ax.plot(xs_plot, ys_plot, color=NAVY, lw=2.3)
    ax.fill_between(xs_plot, ys_plot.min() - 1, ys_plot, color="#DBEAFE", alpha=0.35)
    ax.scatter([g_opt_x], [g_opt_y], color=TEAL, s=110, zorder=5, edgecolor=NAVY)
    ax.annotate(f"Global Optimum\n(x≈{g_opt_x:.2f}, f≈{g_opt_y:.1f})", xy=(g_opt_x, g_opt_y), xytext=(4.8, g_opt_y - 1.0),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.6), fontsize=8.3, fontweight="bold", color=TEAL)
    loc_mask = (xs_plot > 2.5) & (xs_plot < 4.5)
    lx = xs_plot[loc_mask][np.argmax(ys_plot[loc_mask])]
    ly = ys_plot[loc_mask].max()
    ax.scatter([lx], [ly], color=CORAL, s=90, zorder=5, edgecolor=NAVY)
    ax.annotate("Yerel Optimum\n(Erken yakınsama tuzağı)", xy=(lx, ly), xytext=(0.4, ly + 1.9),
                arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.5), fontsize=8.1, fontweight="bold", color=CORAL)
    ax.set_xlabel("Karar Değişkeni (x)")
    ax.set_ylabel("Uygunluk f(x)")
    ax.set_title("A. Çok Tepeli (Multimodal) Uygunluk Yüzeyi", fontsize=11.3, fontweight="bold", color=NAVY)
    ax.grid(True)

    # Panel B: En Iyi Fitness Yakinsama Egrileri
    ax2 = axes[1]
    t = np.arange(gens)
    ax2.axhline(g_opt_y, color=SLATE, ls=":", lw=1.6, label=f"Global Optimum ({g_opt_y:.1f})")
    ax2.plot(t, b_good, color=TEAL, lw=2.6, label="Dengeli GA (pₘ=0.03, pᶜ=0.85, Elitizm)")
    ax2.plot(t, b_prem, color=CORAL, lw=2.4, ls="--", label="Erken Yakınsama (pₘ=0, Yüksek Seçim Baskısı)")
    ax2.plot(t, b_high, color=AMBER, lw=2.0, ls="-.", label="Aşırı Mutasyon (pₘ=0.35, Elitizm Yok → Rastgele)")
    ax2.set_xlabel("Nesil (Generation)")
    ax2.set_ylabel("Popülasyondaki En İyi Uygunluk")
    ax2.set_title("B. Parametre Seçiminin Yakınsamaya Etkisi", fontsize=11.3, fontweight="bold", color=NAVY)
    ax2.legend(loc="lower right", fontsize=7.6, framealpha=0.95)
    ax2.grid(True)

    # Panel C: Genetik Cesitlilik (Standart Sapma)
    ax3 = axes[2]
    ax3.plot(t, d_good, color=TEAL, lw=2.5, label="Dengeli GA (Kontrollü azalma)")
    ax3.plot(t, d_prem, color=CORAL, lw=2.4, ls="--", label="Erken Yakınsama (Çeşitlilik = 0'a çöker!)")
    ax3.plot(t, d_high, color=AMBER, lw=2.0, ls="-.", label="Aşırı Mutasyon (Hiç odaklanamaz)")
    ax3.set_xlabel("Nesil (Generation)")
    ax3.set_ylabel("Popülasyon Çeşitliliği (std(x))")
    ax3.set_title("C. Keşif–Sömürü Dengesi ve Genetik Çeşitlilik", fontsize=11.3, fontweight="bold", color=NAVY)
    ax3.legend(loc="upper right", fontsize=7.8, framealpha=0.95)
    ax3.grid(True)

    fig.suptitle("Genetik Algoritma Dinamikleri: Global Optimum, Erken Yakınsama ve Hiperparametre Etkisi",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.03)
    plt.tight_layout()
    save(fig, "11_ga_yakinsama_ve_erken_yakinsama.png")


# =============================================================================
# 12. Hocanin YZM3217 Slayt 36-41 Calisma Ornegi: f(x) = (a+c+e) - (b+d+f)
# =============================================================================
def fig12_ga_ders_ornegi():
    fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.0))

    # Baslangic Populasyonu
    n0_names = ["x₁ = 435216", "x₂ = 173965", "x₃ = 248012", "x₄ = 908123"]
    n0_fit = [-1, -11, 5, 15]
    # Yeni Populasyon (O1..O4: YZM3217 slayt 39-41)
    # O1=908012 -> (9+8+1)-(0+0+2)=16, O2=248123 -> (2+8+2)-(4+1+3)=4
    # O3=245212 -> (2+5+1)-(4+2+2)=0, O4=438016 -> (4+8+1)-(3+0+6)=4
    n1_names = ["O₁ = 908012", "O₂ = 248123", "O₃ = 245212", "O₄ = 438016"]
    n1_fit = [16, 4, 0, 4]

    ax = axes[0]
    cols0 = [CORAL if v < 0 else (AMBER if v < 10 else TEAL) for v in n0_fit]
    bars0 = ax.bar(n0_names, n0_fit, color=cols0, edgecolor=NAVY, width=0.55)
    ax.axhline(0, color=NAVY, lw=1.1)
    ax.axhline(np.mean(n0_fit), color=BLUE, ls="--", lw=2, label=f"Ortalama = {np.mean(n0_fit):.1f} | Toplam = {sum(n0_fit)}")
    for b, v in zip(bars0, n0_fit):
        ax.text(b.get_x() + b.get_width()/2, v + (0.7 if v >= 0 else -1.5), f"f={v:+d}", ha="center", fontweight="bold", fontsize=9.5)
    ax.set_ylim(-14, 20)
    ax.set_ylabel("Uygunluk f(x) = (a+c+e) - (b+d+f)")
    ax.set_title("A. Başlangıç Popülasyonu (Nesil 0)\nEn iyi: x₄ (+15), En kötü: x₂ (-11 elenir)", fontsize=11.3, fontweight="bold", color=NAVY)
    ax.legend(loc="upper left", fontsize=8.8)
    ax.grid(True, axis="y")

    ax2 = axes[1]
    cols1 = [TEAL, BLUE, AMBER, BLUE]
    bars1 = ax2.bar(n1_names, n1_fit, color=cols1, edgecolor=NAVY, width=0.55)
    ax2.axhline(0, color=NAVY, lw=1.1)
    ax2.axhline(np.mean(n1_fit), color=TEAL, ls="--", lw=2, label=f"Ortalama = {np.mean(n1_fit):.1f} | Toplam = {sum(n1_fit)} (3× Artış!)")
    for b, v in zip(bars1, n1_fit):
        ax2.text(b.get_x() + b.get_width()/2, v + 0.7, f"f={v:+d}", ha="center", fontweight="bold", fontsize=9.5)
    ax2.set_ylim(-14, 20)
    ax2.set_ylabel("Uygunluk f(x) = (a+c+e) - (b+d+f)")
    ax2.set_title("B. Çaprazlama Sonrası Popülasyon (Nesil 1)\nEn iyi: O₁ = 908012 (+16), Negatif birey kalmadı!", fontsize=11.3, fontweight="bold", color=NAVY)
    ax2.legend(loc="upper right", fontsize=8.6)
    ax2.grid(True, axis="y")

    fig.suptitle("YZM3217 Ders Slaydı Çözümlü Örneği: f(x) = (a+c+e) - (b+d+f) — Tek Nesilde Evrimsel Sıçrama",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.02)
    plt.tight_layout()
    save(fig, "12_ga_ornek_problem_cozumu.png")


# =============================================================================
# 13. Uzman Sistemler: Mimari & MYCIN CF Birlestirme Fonksiyonu
# =============================================================================
def fig13_uzman_sistem_cf():
    fig, axes = plt.subplots(1, 2, figsize=(15.0, 5.5), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Panel A: Uzman Sistem Mimarisi (6 bilesen)
    ax = axes[0]
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("A. Klasik Uzman Sistem Mimarisi (6 Temel Bileşen)", fontsize=12, fontweight="bold", color=NAVY)

    def add_box(x, y, w, h, title, sub, fc, ec):
        b = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15,rounding_size=0.25", facecolor=fc, edgecolor=ec, lw=2)
        ax.add_patch(b)
        ax.text(x + w/2, y + h*0.64, title, ha="center", va="center", fontsize=9.0, fontweight="bold", color=ec)
        ax.text(x + w/2, y + h*0.28, sub, ha="center", va="center", fontsize=7.5, color=NAVY)

    add_box(0.4, 7.6, 3.2, 1.6, "Alan Uzmanı &\nBilgi Mühendisi", "Kuralları çıkarır\n(Knowledge Acquisition)", "#FEF3C7", AMBER)
    add_box(4.4, 7.6, 3.6, 1.6, "Bilgi Edinme Alt Sistemi", "Kural doğrulama &\ngüncelleme arayüzü", "#F1F5F9", SLATE)
    add_box(0.4, 4.4, 4.4, 2.0, "BİLGİ TABANI (Knowledge Base)", "IF–THEN üretim kuralları,\nolgular, sezgisel bilgi & CF", "#DBEAFE", BLUE)
    add_box(5.6, 4.4, 4.6, 2.0, "ÇIKARIM MOTORU (Inference)", "İleri / Geri Zincirleme,\nÇatışma Çözme, Rete", "#CCFBF1", TEAL)
    add_box(0.4, 1.2, 4.4, 1.9, "Çalışma Belleği (Working Mem.)", "Anlık kullanıcı verileri,\nara çıkarım gerçekleri", "#EDE9FE", PURPLE)
    add_box(5.6, 1.2, 4.6, 1.9, "Açıklama & Kullanıcı Arayüzü", "'Nasıl?' & 'Neden?' soruları,\nsonuç + gerekçe sunumu", "#FEE2E2", CORAL)

    arrows = [
        ((3.6, 8.4), (4.4, 8.4)),
        ((6.2, 7.6), (3.2, 6.4)),
        ((4.8, 5.4), (5.6, 5.4)),
        ((4.8, 2.2), (5.8, 4.4)),
        ((7.9, 4.4), (7.9, 3.1)),
    ]
    for p1, p2 in arrows:
        ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.6))

    # Panel B: MYCIN CF Birlestirme Egrileri (CF2 degisirken CF_comb)
    ax2 = axes[1]
    cf2 = np.linspace(-0.95, 0.95, 300)
    for cf1, col, lbl in [(0.7, TEAL, "CF₁ = +0.7 (Güçlü destek)"),
                          (0.4, BLUE, "CF₁ = +0.4 (Orta destek)"),
                          (-0.5, CORAL, "CF₁ = -0.5 (Karşı kanıt)")]:
        comb = []
        for c2 in cf2:
            if cf1 > 0 and c2 > 0:
                comb.append(cf1 + c2 * (1 - cf1))
            elif cf1 < 0 and c2 < 0:
                comb.append(cf1 + c2 * (1 + cf1))
            else:
                denom = 1 - min(abs(cf1), abs(c2))
                comb.append((cf1 + c2) / denom if denom > 1e-6 else 0.0)
        ax2.plot(cf2, comb, color=col, lw=2.4, label=lbl)

    ax2.axhline(0, color="#94A3B8", lw=0.9)
    ax2.axvline(0, color="#94A3B8", lw=0.9)
    ax2.scatter([0.6], [0.7 + 0.6 * 0.3], color=NAVY, s=60, zorder=5)
    ax2.annotate("CF₁=+0.7, CF₂=+0.6\n→ CF_comb = +0.88", xy=(0.6, 0.88), xytext=(0.05, 0.82),
                 arrowprops=dict(arrowstyle="->", color=NAVY), fontsize=8.1, fontweight="bold")
    ax2.set_ylim(-1.05, 1.08)
    ax2.set_xlabel("İkinci Kuralın Kesinsizlik Faktörü (CF₂)")
    ax2.set_ylabel("Birleşik Kesinsizlik Faktörü (CF_comb)")
    ax2.set_title("B. MYCIN Paralel Kural Birleştirme (CF₁ ⊕ CF₂)", fontsize=11.8, fontweight="bold", color=NAVY)
    ax2.legend(loc="lower right", fontsize=8.2, framealpha=0.95)
    ax2.grid(True)

    fig.suptitle("Uzman Sistemler: Modüler Mimari ve MYCIN Belirsizlik (Certainty Factor) Matematiği",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.01)
    plt.tight_layout()
    save(fig, "13_uzman_sistem_zincirleme_ve_cf.png")


# =============================================================================
# 14. Bulanik Mantik: Uyelik Fonksiyonlari + Hocanin 26°C Akilli Fan Kontrolu
# =============================================================================
def fig14_bulanik_mantik():
    fig, axes = plt.subplots(1, 3, figsize=(15.8, 5.2))

    # Panel A: Klasik Kume vs Bulanik Kume + En Yaygin 3 Uyelik Fonksiyonu
    ax = axes[0]
    x = np.linspace(0, 40, 500)
    # Ucgen (10, 20, 30)
    tri = np.maximum(0, np.minimum((x - 10) / 10, (30 - x) / 10))
    # Yamuk (0, 0, 12, 18)
    trap = np.maximum(0, np.minimum(1, (18 - x) / 6))
    # Gauss (c=32, sigma=4.5)
    gauss = np.exp(-0.5 * ((x - 32) / 4.5) ** 2)
    # Klasik kume (x >= 25)
    crisp = (x >= 25).astype(float)

    ax.plot(x, crisp, ":", color=SLATE, lw=2.0, label="Klasik (Crisp): T ≥ 25°C")
    ax.plot(x, trap, color=BLUE, lw=2.4, label="Yamuk (a,b,c,d): Soğuk")
    ax.plot(x, tri, color=TEAL, lw=2.4, label="Üçgen (a,b,c): Ilık")
    ax.plot(x, gauss, color=CORAL, lw=2.4, label="Gauss (c,σ): Sıcak")
    ax.fill_between(x, 0, tri, color=TEAL, alpha=0.12)
    ax.set_xlabel("Sıcaklık (°C)")
    ax.set_ylabel("Üyelik Derecesi μ(x)")
    ax.set_ylim(-0.05, 1.15)
    ax.set_title("A. Klasik vs Bulanık & 3 Üyelik Fonksiyonu", fontsize=11.3, fontweight="bold", color=NAVY)
    ax.legend(loc="upper right", fontsize=7.6, framealpha=0.95)
    ax.grid(True)

    # Panel B: Hocanin Cozumlu Ornegi - Giris Bulaniklastirma (T = 26°C -> Ilik=0.4, Sicak=0.6)
    ax2 = axes[1]
    t = np.linspace(10, 38, 400)
    # Oyle tanimlayalim ki T=26°C tam olarak Ilik=0.4 ve Sicak=0.6 versin!
    # Ilik: Ucgen (15, 20, 30) -> (30-26)/(30-20) = 0.4!
    # Sicak: Yamuk (20, 30, 38, 38) -> (26-20)/(30-20) = 0.6!
    # Soguk: Yamuk (10, 10, 15, 20)
    mu_soguk = np.clip((20 - t) / 5, 0, 1)
    mu_ilik = np.maximum(0, np.minimum((t - 15) / 5, (30 - t) / 10))
    mu_sicak = np.clip((t - 20) / 10, 0, 1)

    ax2.plot(t, mu_soguk, color=BLUE, lw=2.2, label="Soğuk")
    ax2.plot(t, mu_ilik, color=TEAL, lw=2.5, label="Ilık")
    ax2.plot(t, mu_sicak, color=CORAL, lw=2.5, label="Sıcak")
    ax2.axvline(26, color=NAVY, ls="--", lw=2.0)
    ax2.scatter([26, 26], [0.4, 0.6], color=[TEAL, CORAL], s=90, zorder=6, edgecolor=NAVY)
    ax2.annotate("μ_Ilık(26°C) = 0.4", xy=(26, 0.4), xytext=(15.2, 0.43),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.5), fontsize=8.6, fontweight="bold", color=TEAL)
    ax2.annotate("μ_Sıcak(26°C) = 0.6", xy=(26, 0.6), xytext=(14.5, 0.67),
                 arrowprops=dict(arrowstyle="->", color=CORAL, lw=1.5), fontsize=8.6, fontweight="bold", color=CORAL)
    ax2.text(26.4, 0.06, "Giriş:\nT = 26°C", fontsize=8.5, fontweight="bold", color=NAVY)
    ax2.set_xlabel("Oda Sıcaklığı (°C)")
    ax2.set_ylabel("Üyelik Derecesi μ(T)")
    ax2.set_ylim(-0.05, 1.15)
    ax2.set_title("B. Adım 1 (Bulanıklaştırma): T = 26°C", fontsize=11.3, fontweight="bold", color=NAVY)
    ax2.legend(loc="upper left", fontsize=8.2)
    ax2.grid(True)

    # Panel C: Adim 2-4 Cikis Birlesimi ve Durulastirma (%74)
    ax3 = axes[2]
    z = np.linspace(0, 100, 500)
    # Cikis kumesi: Orta merkez=%50 (30,50,70), Hizli merkez=%90 (70,90,100)
    out_orta = np.maximum(0, np.minimum((z - 30) / 20, (70 - z) / 20))
    out_hizli = np.maximum(0, np.minimum((z - 70) / 20, (110 - z) / 20))
    clip_orta = np.minimum(0.4, out_orta)
    clip_hizli = np.minimum(0.6, out_hizli)
    agg = np.maximum(clip_orta, clip_hizli)
    z_coa = np.sum(z * agg) / np.sum(agg)
    z_wa = (0.4 * 50 + 0.6 * 90) / (0.4 + 0.6)  # 74.0 (Ders notu sonucu!)

    ax3.plot(z, out_orta, "--", color=TEAL, lw=1.4, alpha=0.7, label="Orta (Merkez %50)")
    ax3.plot(z, out_hizli, "--", color=CORAL, lw=1.4, alpha=0.7, label="Hızlı (Merkez %90)")
    ax3.fill_between(z, 0, agg, color=AMBER, alpha=0.42, label="Birleştirilmiş Alan (Kırpılmış)")
    ax3.plot(z, agg, color=NAVY, lw=2.2)
    ax3.axvline(z_wa, color=PURPLE, lw=2.6, ls="-", label=f"Ağırlıklı Ort. z* = %{z_wa:.0f} (Ders Notu)")
    ax3.axvline(z_coa, color=BLUE, lw=1.8, ls=":", label=f"Sürekli Centroid (COA) ≈ %{z_coa:.1f}")
    ax3.scatter([z_wa], [0.0], color=PURPLE, s=110, zorder=6, marker="^")
    ax3.text(3, 0.52, "z* = (0.4×50 + 0.6×90)\n      / (0.4 + 0.6)\n   = 74 / 1.0 = %74",
             fontsize=8.2, fontweight="bold", color=PURPLE,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#F5F3FF", edgecolor=PURPLE))
    ax3.set_xlabel("Fan Hızı (%)")
    ax3.set_ylabel("Çıkış Üyelik Derecesi μ(z)")
    ax3.set_ylim(-0.05, 1.38)
    ax3.set_title("C. Adım 3–4 (Birleştirme & Durulaştırma)", fontsize=11.3, fontweight="bold", color=NAVY)
    ax3.legend(loc="upper left", fontsize=7.2, framealpha=0.95)
    ax3.grid(True)

    fig.suptitle("Bulanık Mantık (Fuzzy Logic): Üyelik Fonksiyonları ve Akıllı Fan Hızı Kontrolü Çözümü (26°C → %74)",
                 fontsize=13.5, fontweight="bold", color=NAVY, y=1.03)
    plt.tight_layout()
    save(fig, "14_bulanik_mantik_uyelik_ve_mamdani.png")


if __name__ == "__main__":
    fig01_dikw_ve_veri()
    fig02_uzaklik_metrikleri()
    fig03_yz_hiyerarsi_tarihce()
    fig04_bias_variance_roc()
    fig05_karar_agaci_entropi()
    fig06_svm_kernel()
    fig07_knn_kmeans_pca_lda()
    fig08_ysa_aktivasyon()
    fig09_rassal_orman_monte_carlo()
    fig10_ga_operatorler()
    fig11_ga_yakinsama()
    fig12_ga_ders_ornegi()
    fig13_uzman_sistem_cf()
    fig14_bulanik_mantik()
    print("ALL 14 FIGURES GENERATED SUCCESSFULLY!")
