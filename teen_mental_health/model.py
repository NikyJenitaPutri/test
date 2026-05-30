"""
model.py
========
Berisi class Teen yang merepresentasikan satu baris data
dari dataset Teen Mental Health.
"""

from dataclasses import dataclass


@dataclass
class Teen:
    """
    Satu objek Teen = satu remaja dalam dataset.
    Menyimpan semua informasi kesehatan mental remaja tersebut.
    """

    # --- Informasi Dasar ---
    usia: int                        # Usia remaja (tahun)
    gender: str                      # Jenis kelamin: 'male' atau 'female'
    platform: str                    # Media sosial: 'Instagram', 'TikTok', 'Both'

    # --- Kebiasaan Harian ---
    jam_sosmed: float                # Jam per hari pakai media sosial
    jam_tidur: float                 # Jam tidur per malam
    screen_sebelum_tidur: float      # Jam screen time sebelum tidur
    aktivitas_fisik: float           # Jam aktivitas fisik per hari

    # --- Kondisi Akademik & Sosial ---
    nilai_akademik: float            # Nilai akademik (skala 0-4)
    level_interaksi_sosial: str      # Tingkat interaksi: 'low', 'medium', 'high'

    # --- Indikator Kesehatan Mental (skala 1-10) ---
    level_stres: int                 # Tingkat stres
    level_kecemasan: int             # Tingkat kecemasan
    level_kecanduan: int             # Tingkat kecanduan sosmed

    # --- Label Depresi ---
    depresi: int                     # 0 = tidak depresi, 1 = depresi

    def __post_init__(self):
        """Validasi data saat objek dibuat."""
        if self.gender not in ('male', 'female'):
            raise ValueError(f"Gender tidak valid: {self.gender}")
        if not (0 <= self.level_stres <= 10):
            raise ValueError(f"Level stres harus 0-10, dapat: {self.level_stres}")
        if not (0 <= self.level_kecemasan <= 10):
            raise ValueError(f"Level kecemasan harus 0-10, dapat: {self.level_kecemasan}")
        if self.depresi not in (0, 1):
            raise ValueError(f"Label depresi harus 0 atau 1, dapat: {self.depresi}")

    # --- Helper Methods ---

    def adalah_remaja_awal(self) -> bool:
        """Remaja awal jika usia 13-15 tahun."""
        return 13 <= self.usia <= 15

    def kecanduan_tinggi(self) -> bool:
        """Kecanduan dianggap tinggi jika levelnya >= 7."""
        return self.level_kecanduan >= 7

    def tidur_cukup(self) -> bool:
        """Tidur cukup jika >= 7 jam per malam."""
        return self.jam_tidur >= 7.0

    def kategori_stres(self) -> str:
        """Mengembalikan kategori stres dalam bentuk teks."""
        if self.level_stres <= 3:
            return "Rendah"
        elif self.level_stres <= 6:
            return "Sedang"
        else:
            return "Tinggi"

    def __str__(self) -> str:
        status = "Depresi" if self.depresi == 1 else "Tidak Depresi"
        return (f"Remaja [{self.gender}, {self.usia} thn] | "
                f"Platform: {self.platform} | "
                f"Stres: {self.level_stres}/10 | "
                f"Status: {status}")
