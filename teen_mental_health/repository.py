"""
repository.py
=============
Berisi class TeenRepository yang bertugas membaca data CSV
dan menyediakan fungsi-fungsi pencarian/filter data.
"""

import csv
from model import Teen


class TeenRepository:
    """
    Repository = 'gudang data'.
    Tugasnya: baca file CSV dan simpan semua data Teen ke dalam list.
    Kelas lain tidak perlu tahu cara baca CSV — cukup minta ke sini.
    """

    def __init__(self, path_csv: str):
        self._data: list[Teen] = []   # Atribut private, hanya diakses lewat method
        self._path = path_csv
        self._muat_data()

    def _muat_data(self):
        """Membaca file CSV dan mengubah tiap baris menjadi objek Teen."""
        with open(self._path, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for baris in reader:
                teen = Teen(
                    usia=int(baris['age']),
                    gender=baris['gender'],
                    platform=baris['platform_usage'],
                    jam_sosmed=float(baris['daily_social_media_hours']),
                    jam_tidur=float(baris['sleep_hours']),
                    screen_sebelum_tidur=float(baris['screen_time_before_sleep']),
                    aktivitas_fisik=float(baris['physical_activity']),
                    nilai_akademik=float(baris['academic_performance']),
                    level_interaksi_sosial=baris['social_interaction_level'],
                    level_stres=int(baris['stress_level']),
                    level_kecemasan=int(baris['anxiety_level']),
                    level_kecanduan=int(baris['addiction_level']),
                    depresi=int(baris['depression_label']),
                )
                self._data.append(teen)

    # --- Akses Data Dasar ---

    def ambil_semua(self) -> list[Teen]:
        """Mengembalikan seluruh data."""
        return self._data

    def jumlah_data(self) -> int:
        """Mengembalikan jumlah total remaja dalam dataset."""
        return len(self._data)

    # --- Filter Data ---

    def filter_gender(self, gender: str) -> list[Teen]:
        """Filter berdasarkan gender ('male' atau 'female')."""
        return [t for t in self._data if t.gender == gender]

    def filter_platform(self, platform: str) -> list[Teen]:
        """Filter berdasarkan platform media sosial."""
        return [t for t in self._data if t.platform == platform]

    def filter_depresi(self, status: int) -> list[Teen]:
        """Filter berdasarkan status depresi (0 atau 1)."""
        return [t for t in self._data if t.depresi == status]

    def filter_interaksi_sosial(self, level: str) -> list[Teen]:
        """Filter berdasarkan level interaksi sosial ('low', 'medium', 'high')."""
        return [t for t in self._data if t.level_interaksi_sosial == level]

    def statistik_dasar(self) -> dict:
        """Mengembalikan statistik dasar dataset."""
        total = len(self._data)
        return {
            "total_data": total,
            "jumlah_laki": len(self.filter_gender("male")),
            "jumlah_perempuan": len(self.filter_gender("female")),
            "jumlah_depresi": len(self.filter_depresi(1)),
            "jumlah_tidak_depresi": len(self.filter_depresi(0)),
        }
