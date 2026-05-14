from typing import Dict


class Absensi:
    STATUS_HADIR = "Hadir"
    STATUS_IZIN = "Izin"
    STATUS_SAKIT = "Sakit"
    STATUS_ALPHA = "Alpha"

    STATUS_VALID = [
        STATUS_HADIR,
        STATUS_IZIN,
        STATUS_SAKIT,
        STATUS_ALPHA
    ]

    def __init__(
        self,
        id_absensi: str,
        id_karyawan: str,
        tanggal: str,
        status: str,
        jam_masuk: str = "-",
        jam_keluar: str = "-",
        keterangan: str = "-"
    ) -> None:
        self.id_absensi = self._validasi_teks(id_absensi, "ID absensi")
        self.id_karyawan = self._validasi_teks(id_karyawan, "ID karyawan")
        self.tanggal = self._validasi_teks(tanggal, "Tanggal")
        self.status = self._validasi_status(status)
        self.jam_masuk = jam_masuk.strip() if isinstance(jam_masuk, str) and jam_masuk.strip() else "-"
        self.jam_keluar = jam_keluar.strip() if isinstance(jam_keluar, str) and jam_keluar.strip() else "-"
        self.keterangan = keterangan.strip() if isinstance(keterangan, str) and keterangan.strip() else "-"

    def _validasi_teks(self, nilai: str, nama_field: str) -> str:
        if not isinstance(nilai, str):
            raise TypeError(f"{nama_field} harus berupa teks.")

        nilai = nilai.strip()

        if not nilai:
            raise ValueError(f"{nama_field} tidak boleh kosong.")

        return nilai

    def _validasi_status(self, status: str) -> str:
        status = self._validasi_teks(status, "Status absensi")

        if status not in self.STATUS_VALID:
            raise ValueError(
                f"Status absensi tidak valid. Pilih salah satu: {', '.join(self.STATUS_VALID)}"
            )

        return status

    def is_hadir(self) -> bool:
        return self.status == self.STATUS_HADIR

    def is_izin(self) -> bool:
        return self.status == self.STATUS_IZIN

    def is_sakit(self) -> bool:
        return self.status == self.STATUS_SAKIT

    def is_alpha(self) -> bool:
        return self.status == self.STATUS_ALPHA

    def ubah_status(self, status_baru: str, keterangan: str = "-") -> None:
        self.status = self._validasi_status(status_baru)
        self.keterangan = keterangan.strip() if isinstance(keterangan, str) and keterangan.strip() else "-"

    def ubah_jam_kerja(self, jam_masuk: str, jam_keluar: str) -> None:
        self.jam_masuk = self._validasi_teks(jam_masuk, "Jam masuk")
        self.jam_keluar = self._validasi_teks(jam_keluar, "Jam keluar")

    def tampilkan_absensi(self) -> str:
        return (
            f"ID Absensi  : {self.id_absensi}\n"
            f"ID Karyawan : {self.id_karyawan}\n"
            f"Tanggal     : {self.tanggal}\n"
            f"Status      : {self.status}\n"
            f"Jam Masuk   : {self.jam_masuk}\n"
            f"Jam Keluar  : {self.jam_keluar}\n"
            f"Keterangan  : {self.keterangan}"
        )

    def ringkasan_absensi(self) -> str:
        return (
            f"{self.id_absensi} | "
            f"{self.id_karyawan} | "
            f"{self.tanggal} | "
            f"{self.status}"
        )

    def to_dict(self) -> Dict:
        return {
            "id_absensi": self.id_absensi,
            "id_karyawan": self.id_karyawan,
            "tanggal": self.tanggal,
            "status": self.status,
            "jam_masuk": self.jam_masuk,
            "jam_keluar": self.jam_keluar,
            "keterangan": self.keterangan
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Absensi":
        return cls(
            id_absensi=data.get("id_absensi", ""),
            id_karyawan=data.get("id_karyawan", ""),
            tanggal=data.get("tanggal", ""),
            status=data.get("status", ""),
            jam_masuk=data.get("jam_masuk", "-"),
            jam_keluar=data.get("jam_keluar", "-"),
            keterangan=data.get("keterangan", "-")
        )

    def __str__(self) -> str:
        return f"{self.id_karyawan} - {self.tanggal} ({self.status})"

    def __repr__(self) -> str:
        return (
            f"Absensi("
            f"id_absensi='{self.id_absensi}', "
            f"id_karyawan='{self.id_karyawan}', "
            f"tanggal='{self.tanggal}', "
            f"status='{self.status}'"
            f")"
        )