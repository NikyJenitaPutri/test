import os
import sys
import pathlib
from repository import TeenRepository
from service import (
    TeenMentalHealthService,
    PlatformAnalyzer,
    GenderAnalyzer,
    TidurAnalyzer,
    KecanduanAnalyzer,
)
from visualisasi import (
    grafik_platform_vs_stres,
    grafik_gender_perbandingan,
    grafik_tidur_vs_mental,
    grafik_kecanduan_vs_akademik,
)
from export_report import ReportExporter
import test_analisis

PATH_CSV = "Teen_Mental_Health_Dataset.csv"


def cetak_header():
    print("=" * 57)
    print("   SISTEM ANALISIS KESEHATAN MENTAL REMAJA")
    print("   Implementasi Object-Oriented Programming")
    print("   Dataset: Teen Mental Health | Kaggle")
    print("=" * 57)


def cetak_menu():
    print("\nMENU UTAMA:")
    print("  [1] Ringkasan Dataset")
    print("  [2] Analisis per Platform Media Sosial")
    print("  [3] Analisis Berdasarkan Gender")
    print("  [4] Analisis Kebiasaan Tidur")
    print("  [5] Analisis Kecanduan Media Sosial")
    print("  [6] Tampilkan Grafik Visualisasi")
    print("  [7] Export Laporan ke JSON")
    print("  [8] Jalankan Semua Unit Test")
    print("  [0] Keluar")
    print("-" * 57)


def cetak_menu_grafik():
    print("\n  PILIH GRAFIK YANG INGIN DITAMPILKAN:")
    print("  [1] Platform vs Stres, Kecemasan & Kecanduan")
    print("  [2] Perbandingan Gender")
    print("  [3] Kebiasaan Tidur vs Kesehatan Mental")
    print("  [4] Kecanduan Media Sosial vs Nilai Akademik")
    print("  [0] Kembali ke Menu Utama")
    print("-" * 57)


def tampilkan_ringkasan(service: TeenMentalHealthService):
    print("\nRINGKASAN DATASET")
    print("-" * 40)
    r = service.ringkasan_dataset()
    print(f"  Total data remaja    : {r['total_remaja']} orang")
    print(f"  Jumlah depresi       : {r['jumlah_depresi']} orang ({r['persen_depresi']}%)")
    print(f"  Rata-rata stres      : {r['rata_stres']} / 10")
    print(f"  Rata-rata kecemasan  : {r['rata_kecemasan']} / 10")
    print(f"  Rata-rata kecanduan  : {r['rata_kecanduan']} / 10")
    print(f"  Rata-rata jam tidur  : {r['rata_jam_tidur']} jam/malam")
    print(f"  Rata-rata jam sosmed : {r['rata_jam_sosmed']} jam/hari")


def tampilkan_platform(data):
    print("\nANALISIS PLATFORM MEDIA SOSIAL")
    print("-" * 40)
    analyzer = PlatformAnalyzer(data)
    hasil = analyzer.analisis()
    for platform, info in hasil.items():
        print(f"\n  Platform: {platform} ({info['jumlah']} remaja)")
        print(f"    Rata-rata stres      : {info['rata_stres']}/10")
        print(f"    Rata-rata kecemasan  : {info['rata_kecemasan']}/10")
        print(f"    Rata-rata kecanduan  : {info['rata_kecanduan']}/10")
        print(f"    Rata-rata jam sosmed : {info['rata_jam_sosmed']} jam/hari")
        print(f"    Persen depresi       : {info['persen_depresi']}%")


def tampilkan_gender(data):
    print("\nANALISIS BERDASARKAN GENDER")
    print("-" * 40)
    analyzer = GenderAnalyzer(data)
    hasil = analyzer.analisis()
    label = {"male": "Laki-laki", "female": "Perempuan"}
    for g, info in hasil.items():
        print(f"\n  {label[g]} ({info['jumlah']} remaja)")
        print(f"    Rata-rata stres      : {info['rata_stres']}/10")
        print(f"    Rata-rata kecemasan  : {info['rata_kecemasan']}/10")
        print(f"    Rata-rata kecanduan  : {info['rata_kecanduan']}/10")
        print(f"    Rata-rata jam tidur  : {info['rata_tidur']} jam/malam")
        print(f"    Persen depresi       : {info['persen_depresi']}%")


def tampilkan_tidur(data):
    print("\nANALISIS KEBIASAAN TIDUR")
    print("-" * 40)
    analyzer = TidurAnalyzer(data)
    hasil = analyzer.analisis()
    for kelompok, info in hasil.items():
        label = "Tidur CUKUP (>=7 jam)" if "cukup" in kelompok else "Tidur KURANG (<7 jam)"
        print(f"\n  {label} -- {info['jumlah']} remaja")
        print(f"    Rata-rata stres         : {info['rata_stres']}/10")
        print(f"    Rata-rata kecemasan     : {info['rata_kecemasan']}/10")
        print(f"    Rata-rata nilai akademik: {info['rata_nilai_akademik']}")
        print(f"    Persen depresi          : {info['persen_depresi']}%")


def tampilkan_kecanduan(data):
    print("\nANALISIS KECANDUAN MEDIA SOSIAL")
    print("-" * 40)
    analyzer = KecanduanAnalyzer(data)
    hasil = analyzer.analisis()
    for kelompok, info in hasil.items():
        label = "Kecanduan TINGGI (>=7)" if "tinggi" in kelompok else "Kecanduan RENDAH (<7)"
        print(f"\n  {label} -- {info['jumlah']} remaja")
        print(f"    Rata-rata jam sosmed     : {info['rata_jam_sosmed']} jam/hari")
        print(f"    Rata-rata nilai akademik : {info['rata_nilai_akademik']}")
        print(f"    Rata-rata jam tidur      : {info['rata_tidur']} jam/malam")
        print(f"    Persen depresi           : {info['persen_depresi']}%")


def menu_grafik(data, service):
    hasil = service.jalankan_semua()
    while True:
        cetak_menu_grafik()
        pilihan = input("  Pilih grafik (0-4): ").strip()

        if pilihan == "1":
            print("\n  Menampilkan grafik Platform vs Stres, Kecemasan & Kecanduan...")
            grafik_platform_vs_stres(hasil["Analisis Platform Media Sosial"])
        elif pilihan == "2":
            print("\n  Menampilkan grafik Perbandingan Gender...")
            grafik_gender_perbandingan(hasil["Analisis Berdasarkan Gender"])
        elif pilihan == "3":
            print("\n  Menampilkan grafik Kebiasaan Tidur vs Kesehatan Mental...")
            grafik_tidur_vs_mental(hasil["Analisis Kebiasaan Tidur"])
        elif pilihan == "4":
            print("\n  Menampilkan grafik Kecanduan vs Nilai Akademik...")
            grafik_kecanduan_vs_akademik(hasil["Analisis Kecanduan Media Sosial"])
        elif pilihan == "0":
            break
        else:
            print("\n  Pilihan tidak valid. Masukkan angka 0-4.")
            continue

        input("\n  Tekan Enter untuk kembali ke menu grafik...")


def menu_export(data, service):
    print("\nEXPORT LAPORAN KE JSON")
    print("-" * 40)
    nama = input("  Nama file (Enter = otomatis dengan timestamp): ").strip()
    nama_file = nama if nama else None

    print("\n  Mengekspor laporan...")
    exporter = ReportExporter(service, data)
    path_file = exporter.ekspor(nama_file)

    print(f"\n  Laporan berhasil diekspor!")
    print(f"  File: {path_file}")
    print(f"  Isi : metadata, ringkasan dataset, dan semua hasil analisis.")


def menu_unit_test():
    print("\nMENJALANKAN UNIT TEST")
    print("=" * 57)
    print("  Menguji: model, repository, semua analyzer, dan service")
    print("-" * 57)

    lulus, total = test_analisis.jalankan_semua_test()

    print("-" * 57)
    if lulus == total:
        print(f"\n  HASIL: {lulus}/{total} test PASSED")
        print("  Semua unit test berhasil!")
    else:
        gagal = total - lulus
        print(f"\n  HASIL: {lulus}/{total} test PASSED | {gagal} FAILED")
        print("  Ada test yang gagal — periksa output di atas.")
    print()


def main():
    cetak_header()

    if not os.path.exists(PATH_CSV):
        print(f"\nERROR: File '{PATH_CSV}' tidak ditemukan!")
        print("  Pastikan file CSV ada di folder yang sama dengan main.py")
        sys.exit(1)

    print(f"\nMemuat data dari '{PATH_CSV}'...")
    repo    = TeenRepository(PATH_CSV)
    data    = repo.ambil_semua()
    service = TeenMentalHealthService(data)
    print(f"Berhasil memuat {repo.jumlah_data()} data remaja.\n")

    while True:
        cetak_menu()
        pilihan = input("  Masukkan pilihan (0-8): ").strip()

        if pilihan == "1":
            tampilkan_ringkasan(service)
        elif pilihan == "2":
            tampilkan_platform(data)
        elif pilihan == "3":
            tampilkan_gender(data)
        elif pilihan == "4":
            tampilkan_tidur(data)
        elif pilihan == "5":
            tampilkan_kecanduan(data)
        elif pilihan == "6":
            menu_grafik(data, service)
            continue
        elif pilihan == "7":
            menu_export(data, service)
        elif pilihan == "8":
            menu_unit_test()
        elif pilihan == "0":
            print("\nTerima kasih! Program selesai.\n")
            break
        else:
            print("\n  Pilihan tidak valid. Masukkan angka 0-8.")

        input("\n  Tekan Enter untuk kembali ke menu...")


if __name__ == "__main__":
    main()
