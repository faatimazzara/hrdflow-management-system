from typing import Dict
from models.karyawan import Karyawan


class Payroll:
    STATUS_DRAFT = "Draft"
    STATUS_DIPROSES = "Diproses"
    STATUS_DIBAYAR = "Dibayar"
    STATUS_DIBATALKAN = "Dibatalkan"

    STATUS_VALID = [
        STATUS_DRAFT,
        STATUS_DIPROSES,
        STATUS_DIBAYAR,
        STATUS_DIBATALKAN
    ]

    def __init__(
        self,
        id_payroll: str,
        id_karyawan: str,
        nama_karyawan: str,
        jenis_karyawan: str,
        bulan: str,
        tahun: int,
        gaji_karyawan: float,
        uang_lembur: float = 0,
        potongan_lain: float = 0,
        status: str = STATUS_DRAFT,
        tanggal_proses: str = "-"
    ) -> None:
        self.id_payroll = self._validasi_teks(id_payroll, "ID payroll")
        self.id_karyawan = self._validasi_teks(id_karyawan, "ID karyawan")
        self.nama_karyawan = self._validasi_teks(nama_karyawan, "Nama karyawan")
        self.jenis_karyawan = self._validasi_teks(jenis_karyawan, "Jenis karyawan")
        self.bulan = self._validasi_teks(bulan, "Bulan")
        self.tahun = self._validasi_tahun(tahun)
        self.gaji_karyawan = self._validasi_nominal(gaji_karyawan, "Gaji karyawan")
        self.uang_lembur = self._validasi_nominal(uang_lembur, "Uang lembur")
        self.potongan_lain = self._validasi_nominal(potongan_lain, "Potongan lain")
        self.status = self._validasi_status(status)
        self.tanggal_proses = tanggal_proses.strip() if isinstance(tanggal_proses, str) and tanggal_proses.strip() else "-"

    def _validasi_teks(self, nilai: str, nama_field: str) -> str:
        if not isinstance(nilai, str):
            raise TypeError(f"{nama_field} harus berupa teks.")

        nilai = nilai.strip()

        if not nilai:
            raise ValueError(f"{nama_field} tidak boleh kosong.")

        return nilai

    def _validasi_nominal(self, nilai: float, nama_field: str) -> float:
        if not isinstance(nilai, (int, float)):
            raise TypeError(f"{nama_field} harus berupa angka.")

        if nilai < 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai negatif.")

        return float(nilai)

    def _validasi_tahun(self, tahun: int) -> int:
        if not isinstance(tahun, int):
            raise TypeError("Tahun harus berupa bilangan bulat.")

        if tahun < 2000:
            raise ValueError("Tahun tidak valid.")

        return tahun

    def _validasi_status(self, status: str) -> str:
        status = self._validasi_teks(status, "Status payroll")

        if status not in self.STATUS_VALID:
            raise ValueError(
                f"Status payroll tidak valid. Pilih salah satu: {', '.join(self.STATUS_VALID)}"
            )

        return status

    def hitung_total_gaji(self) -> float:
        return self.gaji_karyawan + self.uang_lembur - self.potongan_lain

    def proses_payroll(self, tanggal_proses: str) -> None:
        self.status = self.STATUS_DIPROSES
        self.tanggal_proses = self._validasi_teks(tanggal_proses, "Tanggal proses")

    def tandai_dibayar(self) -> None:
        self.status = self.STATUS_DIBAYAR

    def batalkan_payroll(self) -> None:
        self.status = self.STATUS_DIBATALKAN

    def ubah_uang_lembur(self, nominal: float) -> None:
        self.uang_lembur = self._validasi_nominal(nominal, "Uang lembur")

    def ubah_potongan_lain(self, nominal: float) -> None:
        self.potongan_lain = self._validasi_nominal(nominal, "Potongan lain")

    def tampilkan_slip_gaji(self) -> str:
        return (
            f"ID Payroll    : {self.id_payroll}\n"
            f"ID Karyawan   : {self.id_karyawan}\n"
            f"Nama          : {self.nama_karyawan}\n"
            f"Jenis         : {self.jenis_karyawan}\n"
            f"Periode       : {self.bulan} {self.tahun}\n"
            f"Gaji Karyawan : {self.gaji_karyawan:,.0f}\n"
            f"Uang Lembur   : {self.uang_lembur:,.0f}\n"
            f"Potongan Lain : {self.potongan_lain:,.0f}\n"
            f"Total Gaji    : {self.hitung_total_gaji():,.0f}\n"
            f"Status        : {self.status}\n"
            f"Tgl Proses    : {self.tanggal_proses}"
        )

    def ringkasan_payroll(self) -> str:
        return (
            f"{self.id_payroll} | "
            f"{self.id_karyawan} | "
            f"{self.nama_karyawan} | "
            f"{self.bulan} {self.tahun} | "
            f"{self.hitung_total_gaji():,.0f} | "
            f"{self.status}"
        )

    def to_dict(self) -> Dict:
        return {
            "id_payroll": self.id_payroll,
            "id_karyawan": self.id_karyawan,
            "nama_karyawan": self.nama_karyawan,
            "jenis_karyawan": self.jenis_karyawan,
            "bulan": self.bulan,
            "tahun": self.tahun,
            "gaji_karyawan": self.gaji_karyawan,
            "uang_lembur": self.uang_lembur,
            "potongan_lain": self.potongan_lain,
            "total_gaji": self.hitung_total_gaji(),
            "status": self.status,
            "tanggal_proses": self.tanggal_proses
        }

    @classmethod
    def from_karyawan(
        cls,
        id_payroll: str,
        karyawan: Karyawan,
        bulan: str,
        tahun: int,
        uang_lembur: float = 0,
        potongan_lain: float = 0,
        status: str = STATUS_DRAFT,
        tanggal_proses: str = "-"
    ) -> "Payroll":
        return cls(
            id_payroll=id_payroll,
            id_karyawan=karyawan.id_karyawan,
            nama_karyawan=karyawan.nama,
            jenis_karyawan=karyawan.jenis_karyawan,
            bulan=bulan,
            tahun=tahun,
            gaji_karyawan=karyawan.hitung_gaji(),
            uang_lembur=uang_lembur,
            potongan_lain=potongan_lain,
            status=status,
            tanggal_proses=tanggal_proses
        )

    @classmethod
    def from_dict(cls, data: Dict) -> "Payroll":
        return cls(
            id_payroll=data.get("id_payroll", ""),
            id_karyawan=data.get("id_karyawan", ""),
            nama_karyawan=data.get("nama_karyawan", ""),
            jenis_karyawan=data.get("jenis_karyawan", ""),
            bulan=data.get("bulan", ""),
            tahun=data.get("tahun", 2000),
            gaji_karyawan=data.get("gaji_karyawan", 0),
            uang_lembur=data.get("uang_lembur", 0),
            potongan_lain=data.get("potongan_lain", 0),
            status=data.get("status", cls.STATUS_DRAFT),
            tanggal_proses=data.get("tanggal_proses", "-")
        )

    def __str__(self) -> str:
        return f"{self.nama_karyawan} - {self.bulan} {self.tahun}"

    def __repr__(self) -> str:
        return (
            f"Payroll("
            f"id_payroll='{self.id_payroll}', "
            f"id_karyawan='{self.id_karyawan}', "
            f"nama_karyawan='{self.nama_karyawan}', "
            f"total_gaji={self.hitung_total_gaji()}, "
            f"status='{self.status}'"
            f")"
        )