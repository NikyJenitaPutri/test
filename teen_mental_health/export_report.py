"""
export_report.py
================
Berisi fungsi untuk mengekspor semua hasil analisis ke file JSON.

Konsep OOP yang dipakai:
- Enkapsulasi : ReportExporter menyembunyikan detail serialisasi
- Single Responsibility : satu kelas, satu tugas (export)
"""

import json
import datetime
import pathlib
from service import TeenMentalHealthService, BaseAnalyzer
from model import Teen


class ReportExporter:
    """
    Mengekspor hasil analisis ke file JSON.
    Format laporan mencakup metadata, ringkasan dataset,
    dan semua hasil analisis per kategori.
    """

    def __init__(self, service: TeenMentalHealthService, data: list[Teen]):
        self._service = service
        self._data = data

    def _metadata(self) -> dict:
        """Metadata laporan: timestamp dan info dataset."""
        return {
            "judul": "Laporan Analisis Kesehatan Mental Remaja",
            "dataset": "Teen Mental Health Dataset | Kaggle",
            "diekspor_pada": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "total_data": len(self._data),
        }

    def buat_laporan(self) -> dict:
        """Merangkai seluruh data analisis menjadi satu dict JSON-ready."""
        ringkasan = self._service.ringkasan_dataset()
        semua_analisis = self._service.jalankan_semua()

        return {
            "metadata": self._metadata(),
            "ringkasan_dataset": ringkasan,
            "analisis": semua_analisis,
        }

    def ekspor(self, nama_file: str | None = None) -> str:
        """
        Ekspor laporan ke file JSON.
        Mengembalikan path file yang dibuat.
        """
        if nama_file is None:
            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            nama_file = f"laporan_teen_mental_health_{ts}.json"

        # Simpan di folder yang sama dengan script
        base_dir = pathlib.Path(__file__).parent
        path_file = base_dir / nama_file

        laporan = self.buat_laporan()

        with open(path_file, "w", encoding="utf-8") as f:
            json.dump(laporan, f, ensure_ascii=False, indent=2)

        return str(path_file)
