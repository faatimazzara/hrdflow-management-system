from typing import Dict


class Lembur:
    STATUS_DIAJUKAN = "Diajukan"
    STATUS_DISETUJUI = "Disetujui"
    STATUS_DITOLAK = "Ditolak"

    STATUS_VALID = [
        STATUS_DIAJUKAN,
        STATUS_DISETUJUI,
        STATUS_DITOLAK
    ]

    def __init__(
        self,
        id_lembur: str,
        id_karyawan: str,
        tanggal: str,
        jumlah_jam: float,
        tarif_per_jam: float,
        status: str = STATUS_DIAJUKAN,
        alasan_lembur: str = "-",
        keterangan: str = "-"
    ) -> None:
        self.id_lembur = self._validasi_teks(id_lembur, "ID lembur")
        self.id_karyawan = self._validasi_teks(id_karyawan, "ID karyawan")
        self.tanggal = self._validasi_teks(tanggal, "Tanggal")
        self.jumlah_jam = self._validasi_nominal(jumlah_jam, "Jumlah jam lembur")
        self.tarif_per_jam = self._validasi_nominal(tarif_per_jam, "Tarif per jam")
        self.status = self._validasi_status(status)
        self.alasan_lembur = alasan_lembur.strip() if isinstance(alasan_lembur, str) and alasan_lembur.strip() else "-"
        self.keterangan = keterangan.strip() if isinstance(keterangan, str) and keterangan.strip() else "-"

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

    def _validasi_status(self, status: str) -> str:
        status = self._validasi_teks(status, "Status lembur")

        if status not in self.STATUS_VALID:
            raise ValueError(
                f"Status lembur tidak valid. Pilih salah satu: {', '.join(self.STATUS_VALID)}"
            )

        return status

    def hitung_uang_lembur(self) -> float:
        if self.status != self.STATUS_DISETUJUI:
            return 0

        return self.jumlah_jam * self.tarif_per_jam

    def setujui_lembur(self, keterangan: str = "Lembur disetujui.") -> None:
        self.status = self.STATUS_DISETUJUI
        self.keterangan = keterangan.strip() if isinstance(keterangan, str) and keterangan.strip() else "-"

    def tolak_lembur(self, keterangan: str = "Lembur ditolak.") -> None:
        self.status = self.STATUS_DITOLAK
        self.keterangan = keterangan.strip() if isinstance(keterangan, str) and keterangan.strip() else "-"

    def ubah_data_lembur(
        self,
        jumlah_jam: float,
        tarif_per_jam: float,
        alasan_lembur: str = "-"
    ) -> None:
        self.jumlah_jam = self._validasi_nominal(jumlah_jam, "Jumlah jam lembur")
        self.tarif_per_jam = self._validasi_nominal(tarif_per_jam, "Tarif per jam")
        self.alasan_lembur = alasan_lembur.strip() if isinstance(alasan_lembur, str) and alasan_lembur.strip() else "-"

    def tampilkan_lembur(self) -> str:
        return (
            f"ID Lembur      : {self.id_lembur}\n"
            f"ID Karyawan    : {self.id_karyawan}\n"
            f"Tanggal        : {self.tanggal}\n"
            f"Jumlah Jam     : {self.jumlah_jam:g} jam\n"
            f"Tarif Per Jam  : {self.tarif_per_jam:,.0f}\n"
            f"Status         : {self.status}\n"
            f"Alasan Lembur  : {self.alasan_lembur}\n"
            f"Keterangan     : {self.keterangan}\n"
            f"Uang Lembur    : {self.hitung_uang_lembur():,.0f}"
        )

    def ringkasan_lembur(self) -> str:
        return (
            f"{self.id_lembur} | "
            f"{self.id_karyawan} | "
            f"{self.tanggal} | "
            f"{self.jumlah_jam:g} jam | "
            f"{self.status}"
        )

    def to_dict(self) -> Dict:
        return {
            "id_lembur": self.id_lembur,
            "id_karyawan": self.id_karyawan,
            "tanggal": self.tanggal,
            "jumlah_jam": self.jumlah_jam,
            "tarif_per_jam": self.tarif_per_jam,
            "status": self.status,
            "alasan_lembur": self.alasan_lembur,
            "keterangan": self.keterangan,
            "uang_lembur": self.hitung_uang_lembur()
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Lembur":
        return cls(
            id_lembur=data.get("id_lembur", ""),
            id_karyawan=data.get("id_karyawan", ""),
            tanggal=data.get("tanggal", ""),
            jumlah_jam=data.get("jumlah_jam", 0),
            tarif_per_jam=data.get("tarif_per_jam", 0),
            status=data.get("status", cls.STATUS_DIAJUKAN),
            alasan_lembur=data.get("alasan_lembur", "-"),
            keterangan=data.get("keterangan", "-")
        )

    def __str__(self) -> str:
        return f"{self.id_karyawan} - {self.tanggal} ({self.jumlah_jam:g} jam)"

    def __repr__(self) -> str:
        return (
            f"Lembur("
            f"id_lembur='{self.id_lembur}', "
            f"id_karyawan='{self.id_karyawan}', "
            f"tanggal='{self.tanggal}', "
            f"jumlah_jam={self.jumlah_jam}, "
            f"status='{self.status}'"
            f")"
        )