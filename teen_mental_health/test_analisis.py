import unittest
import sys
import pathlib

# Pastikan folder proyek ada di path
sys.path.insert(0, str(pathlib.Path(__file__).parent))

from model import Teen
from repository import TeenRepository
from service import (
    TeenMentalHealthService,
    PlatformAnalyzer,
    GenderAnalyzer,
    TidurAnalyzer,
    KecanduanAnalyzer,
    BaseAnalyzer,
)


# ============================================================
# DATA SAMPEL (tidak bergantung pada file CSV)
# ============================================================

def buat_teen(gender="male", platform="Instagram",
              jam_sosmed=5.0, jam_tidur=8.0,
              level_stres=3, level_kecemasan=3,
              level_kecanduan=4, nilai_akademik=3.0,
              depresi=0, usia=16) -> Teen:
    """Helper: buat objek Teen dengan nilai default yang bisa di-override."""
    return Teen(
        usia=usia,
        gender=gender,
        platform=platform,
        jam_sosmed=jam_sosmed,
        jam_tidur=jam_tidur,
        screen_sebelum_tidur=1.0,
        aktivitas_fisik=1.0,
        nilai_akademik=nilai_akademik,
        level_interaksi_sosial="medium",
        level_stres=level_stres,
        level_kecemasan=level_kecemasan,
        level_kecanduan=level_kecanduan,
        depresi=depresi,
    )


SAMPLE_DATA = [
    # Instagram — rendah stres, tidur cukup, tidak kecanduan, tidak depresi
    buat_teen("male",   "Instagram", jam_sosmed=3, jam_tidur=8, level_stres=2,
              level_kecemasan=2, level_kecanduan=3, nilai_akademik=3.5, depresi=0),
    buat_teen("female", "Instagram", jam_sosmed=4, jam_tidur=7.5, level_stres=3,
              level_kecemasan=3, level_kecanduan=4, nilai_akademik=3.2, depresi=0),

    # TikTok — stres sedang, tidur kurang, kecanduan tinggi, depresi
    buat_teen("male",   "TikTok", jam_sosmed=7, jam_tidur=5, level_stres=8,
              level_kecemasan=7, level_kecanduan=9, nilai_akademik=2.0, depresi=1),
    buat_teen("female", "TikTok", jam_sosmed=6, jam_tidur=6, level_stres=7,
              level_kecemasan=8, level_kecanduan=8, nilai_akademik=2.2, depresi=1),

    # Both — campuran
    buat_teen("male",   "Both", jam_sosmed=5, jam_tidur=7, level_stres=5,
              level_kecemasan=5, level_kecanduan=6, nilai_akademik=2.8, depresi=0),
    buat_teen("female", "Both", jam_sosmed=8, jam_tidur=5.5, level_stres=9,
              level_kecemasan=9, level_kecanduan=9, nilai_akademik=1.8, depresi=1),
]


# ============================================================
# TEST 1: Model (Teen)
# ============================================================

class TestTeenModel(unittest.TestCase):

    def test_objek_dibuat_dengan_benar(self):
        t = buat_teen("female", "TikTok", level_stres=6, depresi=1)
        self.assertEqual(t.gender, "female")
        self.assertEqual(t.platform, "TikTok")
        self.assertEqual(t.level_stres, 6)
        self.assertEqual(t.depresi, 1)

    def test_gender_tidak_valid_raise_error(self):
        with self.assertRaises(ValueError):
            buat_teen(gender="nonbinary")

    def test_level_stres_diluar_range_raise_error(self):
        with self.assertRaises(ValueError):
            buat_teen(level_stres=11)

    def test_depresi_tidak_valid_raise_error(self):
        with self.assertRaises(ValueError):
            buat_teen(depresi=2)

    def test_kecanduan_tinggi_true_jika_gte7(self):
        t = buat_teen(level_kecanduan=7)
        self.assertTrue(t.kecanduan_tinggi())

    def test_kecanduan_tinggi_false_jika_lt7(self):
        t = buat_teen(level_kecanduan=6)
        self.assertFalse(t.kecanduan_tinggi())

    def test_tidur_cukup_true_jika_gte7(self):
        t = buat_teen(jam_tidur=7.0)
        self.assertTrue(t.tidur_cukup())

    def test_tidur_cukup_false_jika_lt7(self):
        t = buat_teen(jam_tidur=6.9)
        self.assertFalse(t.tidur_cukup())

    def test_kategori_stres_rendah(self):
        self.assertEqual(buat_teen(level_stres=3).kategori_stres(), "Rendah")

    def test_kategori_stres_sedang(self):
        self.assertEqual(buat_teen(level_stres=5).kategori_stres(), "Sedang")

    def test_kategori_stres_tinggi(self):
        self.assertEqual(buat_teen(level_stres=8).kategori_stres(), "Tinggi")


# ============================================================
# TEST 2: BaseAnalyzer — helper rata_rata
# ============================================================

class TestBaseAnalyzer(unittest.TestCase):

    def test_rata_rata_normal(self):
        self.assertAlmostEqual(BaseAnalyzer.rata_rata([2, 4, 6]), 4.0)

    def test_rata_rata_list_kosong_kembalikan_nol(self):
        self.assertEqual(BaseAnalyzer.rata_rata([]), 0.0)

    def test_rata_rata_satu_elemen(self):
        self.assertAlmostEqual(BaseAnalyzer.rata_rata([7.5]), 7.5)


# ============================================================
# TEST 3: PlatformAnalyzer
# ============================================================

class TestPlatformAnalyzer(unittest.TestCase):

    def setUp(self):
        self.hasil = PlatformAnalyzer(SAMPLE_DATA).analisis()

    def test_semua_platform_ada(self):
        self.assertIn("Instagram", self.hasil)
        self.assertIn("TikTok", self.hasil)
        self.assertIn("Both", self.hasil)

    def test_jumlah_instagram_benar(self):
        self.assertEqual(self.hasil["Instagram"]["jumlah"], 2)

    def test_stres_tiktok_lebih_tinggi_dari_instagram(self):
        self.assertGreater(
            self.hasil["TikTok"]["rata_stres"],
            self.hasil["Instagram"]["rata_stres"],
        )

    def test_persen_depresi_dalam_range_0_100(self):
        for platform, info in self.hasil.items():
            self.assertGreaterEqual(info["persen_depresi"], 0)
            self.assertLessEqual(info["persen_depresi"], 100)


# ============================================================
# TEST 4: GenderAnalyzer
# ============================================================

class TestGenderAnalyzer(unittest.TestCase):

    def setUp(self):
        self.hasil = GenderAnalyzer(SAMPLE_DATA).analisis()

    def test_male_dan_female_ada(self):
        self.assertIn("male", self.hasil)
        self.assertIn("female", self.hasil)

    def test_jumlah_gender_sesuai(self):
        self.assertEqual(self.hasil["male"]["jumlah"], 3)
        self.assertEqual(self.hasil["female"]["jumlah"], 3)

    def test_rata_stres_dalam_range(self):
        for g in ["male", "female"]:
            self.assertGreaterEqual(self.hasil[g]["rata_stres"], 0)
            self.assertLessEqual(self.hasil[g]["rata_stres"], 10)

    def test_persen_depresi_dalam_range(self):
        for g in ["male", "female"]:
            self.assertGreaterEqual(self.hasil[g]["persen_depresi"], 0)
            self.assertLessEqual(self.hasil[g]["persen_depresi"], 100)


# ============================================================
# TEST 5: TidurAnalyzer
# ============================================================

class TestTidurAnalyzer(unittest.TestCase):

    def setUp(self):
        self.hasil = TidurAnalyzer(SAMPLE_DATA).analisis()
        self.kunci = list(self.hasil.keys())

    def test_dua_kelompok_ada(self):
        self.assertEqual(len(self.hasil), 2)

    def test_tidur_cukup_stres_lebih_rendah_dari_kurang(self):
        cukup  = self.hasil["tidur_cukup (>=7 jam)"]["rata_stres"]
        kurang = self.hasil["tidur_kurang (<7 jam)"]["rata_stres"]
        self.assertLess(cukup, kurang)

    def test_tidur_cukup_nilai_akademik_lebih_tinggi(self):
        cukup  = self.hasil["tidur_cukup (>=7 jam)"]["rata_nilai_akademik"]
        kurang = self.hasil["tidur_kurang (<7 jam)"]["rata_nilai_akademik"]
        self.assertGreater(cukup, kurang)


# ============================================================
# TEST 6: KecanduanAnalyzer
# ============================================================

class TestKecanduanAnalyzer(unittest.TestCase):

    def setUp(self):
        self.hasil = KecanduanAnalyzer(SAMPLE_DATA).analisis()

    def test_dua_kelompok_ada(self):
        self.assertIn("kecanduan_tinggi (>=7)", self.hasil)
        self.assertIn("kecanduan_rendah (<7)", self.hasil)

    def test_kecanduan_tinggi_depresi_lebih_besar(self):
        tinggi = self.hasil["kecanduan_tinggi (>=7)"]["persen_depresi"]
        rendah = self.hasil["kecanduan_rendah (<7)"]["persen_depresi"]
        self.assertGreater(tinggi, rendah)

    def test_kecanduan_tinggi_nilai_akademik_lebih_rendah(self):
        tinggi = self.hasil["kecanduan_tinggi (>=7)"]["rata_nilai_akademik"]
        rendah = self.hasil["kecanduan_rendah (<7)"]["rata_nilai_akademik"]
        self.assertLess(tinggi, rendah)


# ============================================================
# TEST 7: TeenMentalHealthService
# ============================================================

class TestTeenMentalHealthService(unittest.TestCase):

    def setUp(self):
        self.service = TeenMentalHealthService(SAMPLE_DATA)

    def test_ringkasan_total_benar(self):
        r = self.service.ringkasan_dataset()
        self.assertEqual(r["total_remaja"], 6)

    def test_ringkasan_persen_depresi_dalam_range(self):
        r = self.service.ringkasan_dataset()
        self.assertGreaterEqual(r["persen_depresi"], 0)
        self.assertLessEqual(r["persen_depresi"], 100)

    def test_jalankan_semua_menghasilkan_4_analisis(self):
        semua = self.service.jalankan_semua()
        self.assertEqual(len(semua), 4)

    def test_semua_kunci_analisis_ada(self):
        semua = self.service.jalankan_semua()
        self.assertIn("Analisis Platform Media Sosial", semua)
        self.assertIn("Analisis Berdasarkan Gender", semua)
        self.assertIn("Analisis Kebiasaan Tidur", semua)
        self.assertIn("Analisis Kecanduan Media Sosial", semua)


# ============================================================
# RUNNER: dipakai oleh main.py (Menu 9)
# ============================================================

def jalankan_semua_test() -> tuple[int, int]:
    """
    Jalankan semua unit test secara programatik.
    Mengembalikan (jumlah_lulus, jumlah_total).
    """
    loader = unittest.TestLoader()
    suite  = loader.loadTestsFromModule(sys.modules[__name__])

    runner = unittest.TextTestRunner(verbosity=2, stream=sys.stdout)
    result = runner.run(suite)

    total  = result.testsRun
    gagal  = len(result.failures) + len(result.errors)
    lulus  = total - gagal
    return lulus, total


if __name__ == "__main__":
    unittest.main(verbosity=2)
