"""
service.py
==========
Berisi Abstract Base Class (BaseAnalyzer) dan semua class analyzer
yang mewarisinya. Di sinilah semua logika analisis data dilakukan.

Konsep OOP yang dipakai:
- Abstraksi    : BaseAnalyzer adalah abstract class
- Pewarisan    : Semua analyzer mewarisi BaseAnalyzer
- Polimorfisme : Tiap analyzer punya implementasi analisis() sendiri
- Enkapsulasi  : Data disimpan sebagai atribut protected (_data)
"""

from abc import ABC, abstractmethod
from model import Teen


# ============================================================
# ABSTRACT BASE CLASS
# ============================================================

class BaseAnalyzer(ABC):
    """
    Kelas induk untuk semua analyzer.
    Setiap subclass WAJIB mengimplementasikan method analisis().
    """

    def __init__(self, data: list[Teen], nama: str):
        self._data = data        # Protected: hanya diakses lewat method
        self._nama = nama

    @abstractmethod
    def analisis(self) -> dict:
        """Method abstrak — wajib diimplementasikan oleh subclass."""
        pass

    def nama_analyzer(self) -> str:
        return self._nama

    def jumlah_data(self) -> int:
        return len(self._data)

    @staticmethod
    def rata_rata(nilai: list[float]) -> float:
        """Helper: hitung rata-rata dari list angka."""
        return round(sum(nilai) / len(nilai), 2) if nilai else 0.0


# ============================================================
# SUBCLASS 1: Analisis Platform Media Sosial
# ============================================================

class PlatformAnalyzer(BaseAnalyzer):
    """
    Menganalisis hubungan platform media sosial
    dengan tingkat stres, kecemasan, dan kecanduan remaja.
    """

    def __init__(self, data: list[Teen]):
        super().__init__(data, "Analisis Platform Media Sosial")

    def analisis(self) -> dict:
        """Implementasi wajib dari BaseAnalyzer."""
        platforms = ["Instagram", "TikTok", "Both"]
        hasil = {}

        for p in platforms:
            grup = [t for t in self._data if t.platform == p]
            if not grup:
                continue
            hasil[p] = {
                "jumlah": len(grup),
                "rata_stres": self.rata_rata([t.level_stres for t in grup]),
                "rata_kecemasan": self.rata_rata([t.level_kecemasan for t in grup]),
                "rata_kecanduan": self.rata_rata([t.level_kecanduan for t in grup]),
                "rata_jam_sosmed": self.rata_rata([t.jam_sosmed for t in grup]),
                "persen_depresi": round(
                    sum(t.depresi for t in grup) / len(grup) * 100, 1
                ),
            }
        return hasil


# ============================================================
# SUBCLASS 2: Analisis Gender
# ============================================================

class GenderAnalyzer(BaseAnalyzer):
    """
    Menganalisis perbedaan kondisi kesehatan mental
    antara remaja laki-laki dan perempuan.
    """

    def __init__(self, data: list[Teen]):
        super().__init__(data, "Analisis Berdasarkan Gender")

    def analisis(self) -> dict:
        hasil = {}
        for g in ["male", "female"]:
            grup = [t for t in self._data if t.gender == g]
            hasil[g] = {
                "jumlah": len(grup),
                "rata_stres": self.rata_rata([t.level_stres for t in grup]),
                "rata_kecemasan": self.rata_rata([t.level_kecemasan for t in grup]),
                "rata_kecanduan": self.rata_rata([t.level_kecanduan for t in grup]),
                "rata_tidur": self.rata_rata([t.jam_tidur for t in grup]),
                "persen_depresi": round(
                    sum(t.depresi for t in grup) / len(grup) * 100, 1
                ),
            }
        return hasil


# ============================================================
# SUBCLASS 3: Analisis Kebiasaan Tidur
# ============================================================

class TidurAnalyzer(BaseAnalyzer):
    """
    Menganalisis hubungan kebiasaan tidur
    dengan kondisi kesehatan mental remaja.
    """

    def __init__(self, data: list[Teen]):
        super().__init__(data, "Analisis Kebiasaan Tidur")

    def analisis(self) -> dict:
        tidur_cukup = [t for t in self._data if t.tidur_cukup()]
        tidur_kurang = [t for t in self._data if not t.tidur_cukup()]

        return {
            "tidur_cukup (>=7 jam)": {
                "jumlah": len(tidur_cukup),
                "rata_stres": self.rata_rata([t.level_stres for t in tidur_cukup]),
                "rata_kecemasan": self.rata_rata([t.level_kecemasan for t in tidur_cukup]),
                "rata_nilai_akademik": self.rata_rata([t.nilai_akademik for t in tidur_cukup]),
                "persen_depresi": round(
                    sum(t.depresi for t in tidur_cukup) / len(tidur_cukup) * 100, 1
                ) if tidur_cukup else 0,
            },
            "tidur_kurang (<7 jam)": {
                "jumlah": len(tidur_kurang),
                "rata_stres": self.rata_rata([t.level_stres for t in tidur_kurang]),
                "rata_kecemasan": self.rata_rata([t.level_kecemasan for t in tidur_kurang]),
                "rata_nilai_akademik": self.rata_rata([t.nilai_akademik for t in tidur_kurang]),
                "persen_depresi": round(
                    sum(t.depresi for t in tidur_kurang) / len(tidur_kurang) * 100, 1
                ) if tidur_kurang else 0,
            },
        }


# ============================================================
# SUBCLASS 4: Analisis Kecanduan Media Sosial
# ============================================================

class KecanduanAnalyzer(BaseAnalyzer):
    """
    Menganalisis tingkat kecanduan media sosial
    dan dampaknya terhadap nilai akademik dan kesehatan mental.
    """

    def __init__(self, data: list[Teen]):
        super().__init__(data, "Analisis Kecanduan Media Sosial")

    def analisis(self) -> dict:
        kecanduan_tinggi = [t for t in self._data if t.kecanduan_tinggi()]
        kecanduan_rendah = [t for t in self._data if not t.kecanduan_tinggi()]

        return {
            "kecanduan_tinggi (>=7)": {
                "jumlah": len(kecanduan_tinggi),
                "rata_jam_sosmed": self.rata_rata([t.jam_sosmed for t in kecanduan_tinggi]),
                "rata_nilai_akademik": self.rata_rata([t.nilai_akademik for t in kecanduan_tinggi]),
                "rata_tidur": self.rata_rata([t.jam_tidur for t in kecanduan_tinggi]),
                "persen_depresi": round(
                    sum(t.depresi for t in kecanduan_tinggi) / len(kecanduan_tinggi) * 100, 1
                ) if kecanduan_tinggi else 0,
            },
            "kecanduan_rendah (<7)": {
                "jumlah": len(kecanduan_rendah),
                "rata_jam_sosmed": self.rata_rata([t.jam_sosmed for t in kecanduan_rendah]),
                "rata_nilai_akademik": self.rata_rata([t.nilai_akademik for t in kecanduan_rendah]),
                "rata_tidur": self.rata_rata([t.jam_tidur for t in kecanduan_rendah]),
                "persen_depresi": round(
                    sum(t.depresi for t in kecanduan_rendah) / len(kecanduan_rendah) * 100, 1
                ) if kecanduan_rendah else 0,
            },
        }


# ============================================================
# SERVICE: Mengorkestrasi semua analyzer
# ============================================================

class TeenMentalHealthService:
    """
    Service = pengatur utama program.
    Tugasnya menjalankan semua analyzer dan menyajikan hasilnya.
    """

    def __init__(self, data: list[Teen]):
        self._data = data
        # Daftar semua analyzer — polimorfisme: semua punya .analisis()
        self._analyzers: list[BaseAnalyzer] = [
            PlatformAnalyzer(data),
            GenderAnalyzer(data),
            TidurAnalyzer(data),
            KecanduanAnalyzer(data),
        ]

    def jalankan_semua(self) -> dict:
        """Menjalankan semua analyzer sekaligus."""
        hasil = {}
        for analyzer in self._analyzers:
            hasil[analyzer.nama_analyzer()] = analyzer.analisis()
        return hasil

    def ringkasan_dataset(self) -> dict:
        """Mengembalikan ringkasan cepat seluruh dataset."""
        total = len(self._data)
        depresi = sum(t.depresi for t in self._data)
        return {
            "total_remaja": total,
            "jumlah_depresi": depresi,
            "persen_depresi": round(depresi / total * 100, 1),
            "rata_stres": BaseAnalyzer.rata_rata([t.level_stres for t in self._data]),
            "rata_kecemasan": BaseAnalyzer.rata_rata([t.level_kecemasan for t in self._data]),
            "rata_kecanduan": BaseAnalyzer.rata_rata([t.level_kecanduan for t in self._data]),
            "rata_jam_tidur": BaseAnalyzer.rata_rata([t.jam_tidur for t in self._data]),
            "rata_jam_sosmed": BaseAnalyzer.rata_rata([t.jam_sosmed for t in self._data]),
        }
