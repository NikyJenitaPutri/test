
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


# ============================================================
# GRAFIK 1 — Platform vs Stres, Kecemasan & Kecanduan (Menu 2)
# ============================================================

def grafik_platform_vs_stres(hasil_platform: dict):
    """Grafik batang: perbandingan rata-rata stres per platform."""
    platforms = list(hasil_platform.keys())
    stres = [hasil_platform[p]["rata_stres"] for p in platforms]
    kecemasan = [hasil_platform[p]["rata_kecemasan"] for p in platforms]
    kecanduan = [hasil_platform[p]["rata_kecanduan"] for p in platforms]

    x = range(len(platforms))
    lebar = 0.25

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar([i - lebar for i in x], stres,    lebar, label="Stres",    color="#e74c3c")
    ax.bar(list(x),                 kecemasan, lebar, label="Kecemasan", color="#f39c12")
    ax.bar([i + lebar for i in x], kecanduan, lebar, label="Kecanduan", color="#9b59b6")

    ax.set_title("Rata-rata Stres, Kecemasan & Kecanduan per Platform",
                 fontsize=13, fontweight="bold")
    ax.set_xlabel("Platform Media Sosial")
    ax.set_ylabel("Nilai Rata-rata (skala 1–10)")
    ax.set_xticks(list(x))
    ax.set_xticklabels(platforms)
    ax.legend()
    ax.set_ylim(0, 10)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


# ============================================================
# GRAFIK 2 — Gender (Menu 3)
# ============================================================

def grafik_gender_perbandingan(hasil_gender: dict):
    """Grafik batang: perbandingan kondisi mental antara laki-laki dan perempuan."""
    kategori   = ["rata_stres", "rata_kecemasan", "rata_kecanduan", "rata_tidur"]
    label_tampil = ["Stres", "Kecemasan", "Kecanduan", "Jam Tidur"]
    warna = {"male": "#3498db", "female": "#e91e8c"}

    x = range(len(kategori))
    lebar = 0.35

    fig, ax = plt.subplots(figsize=(9, 5))
    for i, gender in enumerate(["male", "female"]):
        nilai = [hasil_gender[gender][k] for k in kategori]
        posisi = [p + (i - 0.5) * lebar for p in x]
        ax.bar(posisi, nilai, lebar,
               label="Laki-laki" if gender == "male" else "Perempuan",
               color=warna[gender], alpha=0.85)

    ax.set_title("Perbandingan Kondisi Mental: Laki-laki vs Perempuan",
                 fontsize=13, fontweight="bold")
    ax.set_ylabel("Nilai Rata-rata")
    ax.set_xticks(list(x))
    ax.set_xticklabels(label_tampil)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.show()


# ============================================================
# GRAFIK 3 — Kebiasaan Tidur (Menu 4)
# ============================================================

def grafik_tidur_vs_mental(hasil_tidur: dict):
    """Grafik batang: dampak tidur cukup vs kurang terhadap kesehatan mental."""
    kelompok    = list(hasil_tidur.keys())
    label_bersih = ["Tidur Cukup\n(≥7 jam)", "Tidur Kurang\n(<7 jam)"]
    stres       = [hasil_tidur[k]["rata_stres"]    for k in kelompok]
    kecemasan   = [hasil_tidur[k]["rata_kecemasan"] for k in kelompok]
    depresi     = [hasil_tidur[k]["persen_depresi"] for k in kelompok]

    fig, axes = plt.subplots(1, 3, figsize=(12, 5))
    fig.suptitle("Dampak Kebiasaan Tidur terhadap Kesehatan Mental",
                 fontsize=13, fontweight="bold")

    warna = ["#27ae60", "#e74c3c"]
    for ax, nilai, judul in zip(axes,
                                [stres, kecemasan, depresi],
                                ["Rata-rata Stres", "Rata-rata Kecemasan", "% Depresi"]):
        bars = ax.bar(label_bersih, nilai, color=warna, alpha=0.85, width=0.5)
        ax.set_title(judul, fontsize=11)
        ax.set_ylim(0, max(nilai) * 1.3)
        ax.grid(axis="y", alpha=0.3)
        for bar, val in zip(bars, nilai):
            ax.text(bar.get_x() + bar.get_width() / 2,
                    bar.get_height() + 0.1,
                    str(val), ha="center", va="bottom", fontweight="bold")

    plt.tight_layout()
    plt.show()


# ============================================================
# GRAFIK 4 — Kecanduan Media Sosial (Menu 5)
# ============================================================

def grafik_kecanduan_vs_akademik(hasil_kecanduan: dict):
    """Grafik pie + bar: dampak kecanduan sosmed terhadap nilai akademik."""
    kelompok    = list(hasil_kecanduan.keys())
    label_bersih = ["Kecanduan\nTinggi (≥7)", "Kecanduan\nRendah (<7)"]
    jumlah       = [hasil_kecanduan[k]["jumlah"]            for k in kelompok]
    nilai_akademik = [hasil_kecanduan[k]["rata_nilai_akademik"] for k in kelompok]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
    fig.suptitle("Kecanduan Media Sosial vs Nilai Akademik",
                 fontsize=13, fontweight="bold")

    warna_pie = ["#e74c3c", "#27ae60"]
    ax1.pie(jumlah, labels=label_bersih, colors=warna_pie,
            autopct="%1.1f%%", startangle=90, textprops={"fontsize": 10})
    ax1.set_title("Proporsi Tingkat Kecanduan")

    bars = ax2.bar(label_bersih, nilai_akademik, color=warna_pie, width=0.4, alpha=0.85)
    ax2.set_title("Rata-rata Nilai Akademik")
    ax2.set_ylabel("Nilai (skala 0–4)")
    ax2.set_ylim(0, 4)
    ax2.grid(axis="y", alpha=0.3)
    for bar, val in zip(bars, nilai_akademik):
        ax2.text(bar.get_x() + bar.get_width() / 2,
                 bar.get_height() + 0.05,
                 str(val), ha="center", va="bottom", fontweight="bold")

    plt.tight_layout()
    plt.show()


# ============================================================
# GRAFIK 5 — Persentase Depresi per Platform (bonus)
# ============================================================

def grafik_depresi_per_platform(hasil_platform: dict):
    """Grafik batang horizontal: persentase depresi per platform."""
    platforms = list(hasil_platform.keys())
    persen    = [hasil_platform[p]["persen_depresi"] for p in platforms]

    fig, ax = plt.subplots(figsize=(8, 4))
    warna = ["#e74c3c" if p > 30 else "#f39c12" if p > 20 else "#27ae60" for p in persen]
    bars = ax.barh(platforms, persen, color=warna, alpha=0.85)

    ax.set_title("Persentase Remaja Depresi per Platform",
                 fontsize=13, fontweight="bold")
    ax.set_xlabel("Persentase (%)")
    ax.set_xlim(0, 100)
    ax.grid(axis="x", alpha=0.3)

    for bar, val in zip(bars, persen):
        ax.text(bar.get_width() + 1,
                bar.get_y() + bar.get_height() / 2,
                f"{val}%", va="center", fontweight="bold")

    patch_merah  = mpatches.Patch(color="#e74c3c", label="> 30% (Tinggi)")
    patch_kuning = mpatches.Patch(color="#f39c12", label="20–30% (Sedang)")
    patch_hijau  = mpatches.Patch(color="#27ae60", label="< 20% (Rendah)")
    ax.legend(handles=[patch_merah, patch_kuning, patch_hijau], loc="lower right")

    plt.tight_layout()
    plt.show()


# ============================================================
# Helper: tampilkan semua grafik sekaligus
# ============================================================

def tampilkan_semua_grafik(hasil_analisis: dict):
    """Menampilkan semua grafik satu per satu."""
    print("\n  Menampilkan grafik... (tutup jendela untuk lanjut)\n")

    print("  [1/5] Platform vs Stres, Kecemasan & Kecanduan")
    grafik_platform_vs_stres(hasil_analisis["Analisis Platform Media Sosial"])

    print("  [2/5] Perbandingan Gender")
    grafik_gender_perbandingan(hasil_analisis["Analisis Berdasarkan Gender"])

    print("  [3/5] Kebiasaan Tidur vs Kesehatan Mental")
    grafik_tidur_vs_mental(hasil_analisis["Analisis Kebiasaan Tidur"])

    print("  [4/5] Kecanduan vs Nilai Akademik")
    grafik_kecanduan_vs_akademik(hasil_analisis["Analisis Kecanduan Media Sosial"])

    print("  [5/5] Persentase Depresi per Platform")
    grafik_depresi_per_platform(hasil_analisis["Analisis Platform Media Sosial"])

    print("\n  Semua grafik selesai ditampilkan.")
