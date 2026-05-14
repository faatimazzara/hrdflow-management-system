from typing import Dict, List, Any


class LaporanService:
    def __init__(
        self,
        karyawan_service,
        absensi_service=None,
        lembur_service=None,
        payroll_service=None
    ) -> None:
        self.karyawan_service = karyawan_service
        self.absensi_service = absensi_service
        self.lembur_service = lembur_service
        self.payroll_service = payroll_service

    def laporan_data_karyawan(self) -> List[Dict]:
        return self.karyawan_service.ambil_semua_karyawan()

    def laporan_karyawan_aktif(self) -> List[Dict]:
        return self.karyawan_service.ambil_karyawan_aktif()

    def laporan_karyawan_by_jenis(self, jenis_karyawan: str) -> List[Dict]:
        return self.karyawan_service.filter_karyawan_by_jenis(jenis_karyawan)

    def laporan_karyawan_by_departemen(self, departemen: str) -> List[Dict]:
        return self.karyawan_service.filter_karyawan_by_departemen(departemen)

    def laporan_absensi(self) -> List[Dict]:
        if self.absensi_service is None:
            return []

        return self.absensi_service.ambil_semua_absensi()

    def laporan_absensi_karyawan(self, id_karyawan: str) -> List[Dict]:
        if self.absensi_service is None:
            return []

        return self.absensi_service.cari_absensi_by_karyawan(id_karyawan)

    def laporan_absensi_tanggal(self, tanggal: str) -> List[Dict]:
        if self.absensi_service is None:
            return []

        return self.absensi_service.cari_absensi_by_tanggal(tanggal)

    def laporan_lembur(self) -> List[Dict]:
        if self.lembur_service is None:
            return []

        return self.lembur_service.ambil_semua_lembur()

    def laporan_lembur_karyawan(self, id_karyawan: str) -> List[Dict]:
        if self.lembur_service is None:
            return []

        return self.lembur_service.cari_lembur_by_karyawan(id_karyawan)

    def laporan_payroll(self) -> List[Dict]:
        if self.payroll_service is None:
            return []

        return self.payroll_service.ambil_semua_payroll()

    def laporan_payroll_karyawan(self, id_karyawan: str) -> List[Dict]:
        if self.payroll_service is None:
            return []

        return self.payroll_service.cari_payroll_by_karyawan(id_karyawan)

    def laporan_payroll_periode(self, bulan: str, tahun: int) -> List[Dict]:
        if self.payroll_service is None:
            return []

        return self.payroll_service.cari_payroll_by_periode(bulan, tahun)

    def statistik_karyawan(self) -> Dict[str, Any]:
        semua_karyawan = self.karyawan_service.ambil_semua_karyawan()
        total_karyawan = len(semua_karyawan)
        total_aktif = self.karyawan_service.hitung_jumlah_karyawan_aktif()
        total_nonaktif = total_karyawan - total_aktif

        return {
            "total_karyawan": total_karyawan,
            "total_karyawan_aktif": total_aktif,
            "total_karyawan_nonaktif": total_nonaktif,
            "jumlah_by_jenis": self.karyawan_service.hitung_jumlah_by_jenis(),
            "jumlah_by_departemen": self.karyawan_service.hitung_jumlah_by_departemen(),
            "estimasi_total_gaji": self.karyawan_service.hitung_total_gaji_semua_karyawan()
        }

    def statistik_absensi(self) -> Dict[str, Any]:
        if self.absensi_service is None:
            return {
                "total_absensi": 0,
                "hadir": 0,
                "izin": 0,
                "sakit": 0,
                "alpha": 0
            }

        semua_absensi = self.absensi_service.ambil_semua_absensi()

        statistik = {
            "total_absensi": len(semua_absensi),
            "hadir": 0,
            "izin": 0,
            "sakit": 0,
            "alpha": 0
        }

        for absensi in semua_absensi:
            status = absensi.get("status", "").lower()

            if status == "hadir":
                statistik["hadir"] += 1
            elif status == "izin":
                statistik["izin"] += 1
            elif status == "sakit":
                statistik["sakit"] += 1
            elif status == "alpha":
                statistik["alpha"] += 1

        return statistik

    def statistik_absensi_karyawan(self, id_karyawan: str) -> Dict[str, int]:
        if self.absensi_service is None:
            return {
                "Hadir": 0,
                "Izin": 0,
                "Sakit": 0,
                "Alpha": 0
            }

        return self.absensi_service.rekap_absensi_karyawan(id_karyawan)

    def statistik_lembur(self) -> Dict[str, Any]:
        if self.lembur_service is None:
            return {
                "total_data_lembur": 0,
                "total_uang_lembur": 0,
                "rekap_status": {}
            }

        semua_lembur = self.lembur_service.ambil_semua_lembur()

        return {
            "total_data_lembur": len(semua_lembur),
            "total_uang_lembur": self.lembur_service.hitung_total_semua_uang_lembur(),
            "rekap_status": self.lembur_service.rekap_lembur_by_status()
        }

    def statistik_payroll(self) -> Dict[str, Any]:
        if self.payroll_service is None:
            return {
                "total_data_payroll": 0,
                "total_gaji_semua": 0,
                "rekap_status": {}
            }

        semua_payroll = self.payroll_service.ambil_semua_payroll()

        return {
            "total_data_payroll": len(semua_payroll),
            "total_gaji_semua": self.payroll_service.hitung_total_gaji_semua(),
            "rekap_status": self.payroll_service.rekap_payroll_by_status()
        }

    def statistik_payroll_periode(self, bulan: str, tahun: int) -> Dict[str, Any]:
        if self.payroll_service is None:
            return {
                "bulan": bulan,
                "tahun": tahun,
                "total_data_payroll": 0,
                "total_gaji_periode": 0
            }

        data_payroll = self.payroll_service.cari_payroll_by_periode(bulan, tahun)

        return {
            "bulan": bulan,
            "tahun": tahun,
            "total_data_payroll": len(data_payroll),
            "total_gaji_periode": self.payroll_service.hitung_total_gaji_periode(
                bulan,
                tahun
            )
        }

    def dashboard_hrd(self) -> Dict[str, Any]:
        return {
            "statistik_karyawan": self.statistik_karyawan(),
            "statistik_absensi": self.statistik_absensi(),
            "statistik_lembur": self.statistik_lembur(),
            "statistik_payroll": self.statistik_payroll()
        }

    def cari_ringkasan_karyawan(self, keyword: str) -> List[Dict]:
        return self.karyawan_service.cari_karyawan_by_nama(keyword)

    def buat_ringkasan_laporan(self) -> Dict[str, Any]:
        statistik_karyawan = self.statistik_karyawan()
        statistik_absensi = self.statistik_absensi()
        statistik_lembur = self.statistik_lembur()
        statistik_payroll = self.statistik_payroll()

        return {
            "total_karyawan": statistik_karyawan.get("total_karyawan", 0),
            "total_karyawan_aktif": statistik_karyawan.get("total_karyawan_aktif", 0),
            "total_absensi": statistik_absensi.get("total_absensi", 0),
            "total_lembur": statistik_lembur.get("total_data_lembur", 0),
            "total_payroll": statistik_payroll.get("total_data_payroll", 0),
            "total_uang_lembur": statistik_lembur.get("total_uang_lembur", 0),
            "total_gaji_semua": statistik_payroll.get("total_gaji_semua", 0)
        }

    def format_ringkasan_laporan(self) -> str:
        ringkasan = self.buat_ringkasan_laporan()

        return (
            f"Total Karyawan       : {ringkasan['total_karyawan']}\n"
            f"Karyawan Aktif       : {ringkasan['total_karyawan_aktif']}\n"
            f"Total Data Absensi   : {ringkasan['total_absensi']}\n"
            f"Total Data Lembur    : {ringkasan['total_lembur']}\n"
            f"Total Data Payroll   : {ringkasan['total_payroll']}\n"
            f"Total Uang Lembur    : {ringkasan['total_uang_lembur']:,.0f}\n"
            f"Total Gaji Payroll   : {ringkasan['total_gaji_semua']:,.0f}"
        )