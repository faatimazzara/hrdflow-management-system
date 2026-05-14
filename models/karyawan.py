from typing import Dict
from models.pengguna import Pengguna


class Karyawan(Pengguna):
    JENIS_TETAP = "Tetap"
    JENIS_KONTRAK = "Kontrak"
    JENIS_MAGANG = "Magang"

    JENIS_VALID = [
        JENIS_TETAP,
        JENIS_KONTRAK,
        JENIS_MAGANG
    ]

    def __init__(
        self,
        id_pengguna: str,
        nama: str,
        username: str,
        password: str,
        id_karyawan: str,
        jabatan: str,
        departemen: str,
        gaji_pokok: float,
        jenis_karyawan: str,
        email: str = "-",
        no_telepon: str = "-",
        status_aktif: bool = True,
        alamat: str = "-",
        tanggal_masuk: str = "-"
    ) -> None:
        super().__init__(
            id_pengguna=id_pengguna,
            nama=nama,
            username=username,
            password=password,
            role=Pengguna.ROLE_KARYAWAN,
            email=email,
            no_telepon=no_telepon,
            status_aktif=status_aktif
        )

        self.id_karyawan = self._validasi_teks(id_karyawan, "ID karyawan")
        self.jabatan = self._validasi_teks(jabatan, "Jabatan")
        self.departemen = self._validasi_teks(departemen, "Departemen")
        self.gaji_pokok = self._validasi_nominal(gaji_pokok, "Gaji pokok")
        self.jenis_karyawan = self._validasi_jenis_karyawan(jenis_karyawan)
        self.alamat = alamat.strip() if isinstance(alamat, str) and alamat.strip() else "-"
        self.tanggal_masuk = tanggal_masuk.strip() if isinstance(tanggal_masuk, str) and tanggal_masuk.strip() else "-"

    def _validasi_nominal(self, nilai: float, nama_field: str) -> float:
        if not isinstance(nilai, (int, float)):
            raise TypeError(f"{nama_field} harus berupa angka.")

        if nilai < 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai negatif.")

        return float(nilai)

    def _validasi_jenis_karyawan(self, jenis_karyawan: str) -> str:
        jenis_karyawan = self._validasi_teks(jenis_karyawan, "Jenis karyawan")

        if jenis_karyawan not in self.JENIS_VALID:
            raise ValueError(
                f"Jenis karyawan tidak valid. Pilih salah satu: {', '.join(self.JENIS_VALID)}"
            )

        return jenis_karyawan

    def hitung_gaji(self) -> float:
        return self.gaji_pokok

    def hitung_lembur(self, jumlah_jam: float, tarif_per_jam: float) -> float:
        jumlah_jam = self._validasi_nominal(jumlah_jam, "Jumlah jam lembur")
        tarif_per_jam = self._validasi_nominal(tarif_per_jam, "Tarif lembur per jam")

        return jumlah_jam * tarif_per_jam

    def hitung_potongan_absensi(self, jumlah_alpha: int, potongan_per_alpha: float) -> float:
        if not isinstance(jumlah_alpha, int):
            raise TypeError("Jumlah alpha harus berupa bilangan bulat.")

        if jumlah_alpha < 0:
            raise ValueError("Jumlah alpha tidak boleh bernilai negatif.")

        potongan_per_alpha = self._validasi_nominal(
            potongan_per_alpha,
            "Potongan per alpha"
        )

        return jumlah_alpha * potongan_per_alpha

    def ubah_jabatan(self, jabatan_baru: str) -> None:
        self.jabatan = self._validasi_teks(jabatan_baru, "Jabatan baru")

    def ubah_departemen(self, departemen_baru: str) -> None:
        self.departemen = self._validasi_teks(departemen_baru, "Departemen baru")

    def ubah_gaji_pokok(self, gaji_baru: float) -> None:
        self.gaji_pokok = self._validasi_nominal(gaji_baru, "Gaji pokok baru")

    def tampilkan_info(self) -> str:
        return (
            f"{super().tampilkan_info()}\n"
            f"ID Karyawan : {self.id_karyawan}\n"
            f"Jabatan     : {self.jabatan}\n"
            f"Departemen  : {self.departemen}\n"
            f"Jenis       : {self.jenis_karyawan}\n"
            f"Gaji Pokok  : {self.gaji_pokok:,.0f}\n"
            f"Tgl Masuk   : {self.tanggal_masuk}\n"
            f"Alamat      : {self.alamat}"
        )

    def ringkasan_karyawan(self) -> str:
        return (
            f"{self.id_karyawan} | "
            f"{self.nama} | "
            f"{self.jabatan} | "
            f"{self.departemen} | "
            f"{self.jenis_karyawan}"
        )

    def to_dict(self) -> Dict:
        data = super().to_dict()
        data.update({
            "id_karyawan": self.id_karyawan,
            "jabatan": self.jabatan,
            "departemen": self.departemen,
            "gaji_pokok": self.gaji_pokok,
            "jenis_karyawan": self.jenis_karyawan,
            "alamat": self.alamat,
            "tanggal_masuk": self.tanggal_masuk
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict) -> "Karyawan":
        return cls(
            id_pengguna=data.get("id_pengguna", ""),
            nama=data.get("nama", ""),
            username=data.get("username", ""),
            password=data.get("password", ""),
            id_karyawan=data.get("id_karyawan", ""),
            jabatan=data.get("jabatan", ""),
            departemen=data.get("departemen", ""),
            gaji_pokok=data.get("gaji_pokok", 0),
            jenis_karyawan=data.get("jenis_karyawan", ""),
            email=data.get("email", "-"),
            no_telepon=data.get("no_telepon", "-"),
            status_aktif=data.get("status_aktif", True),
            alamat=data.get("alamat", "-"),
            tanggal_masuk=data.get("tanggal_masuk", "-")
        )

    def __str__(self) -> str:
        return f"{self.nama} - {self.jabatan} ({self.jenis_karyawan})"

    def __repr__(self) -> str:
        return (
            f"Karyawan("
            f"id_karyawan='{self.id_karyawan}', "
            f"nama='{self.nama}', "
            f"jabatan='{self.jabatan}', "
            f"departemen='{self.departemen}', "
            f"jenis_karyawan='{self.jenis_karyawan}'"
            f")"
        )