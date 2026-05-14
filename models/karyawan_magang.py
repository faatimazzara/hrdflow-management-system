from typing import Dict
from models.karyawan import Karyawan


class KaryawanMagang(Karyawan):
    def __init__(
        self,
        id_pengguna: str,
        nama: str,
        username: str,
        password: str,
        id_karyawan: str,
        jabatan: str,
        departemen: str,
        gaji_pokok: float = 0,
        email: str = "-",
        no_telepon: str = "-",
        status_aktif: bool = True,
        alamat: str = "-",
        tanggal_masuk: str = "-",
        asal_kampus: str = "-",
        jurusan: str = "-",
        tanggal_mulai_magang: str = "-",
        tanggal_selesai_magang: str = "-",
        durasi_magang_bulan: int = 0,
        uang_saku: float = 0,
        bonus_magang: float = 0,
        potongan_absensi: float = 0
    ) -> None:
        super().__init__(
            id_pengguna=id_pengguna,
            nama=nama,
            username=username,
            password=password,
            id_karyawan=id_karyawan,
            jabatan=jabatan,
            departemen=departemen,
            gaji_pokok=gaji_pokok,
            jenis_karyawan=Karyawan.JENIS_MAGANG,
            email=email,
            no_telepon=no_telepon,
            status_aktif=status_aktif,
            alamat=alamat,
            tanggal_masuk=tanggal_masuk
        )

        self.asal_kampus = self._validasi_teks(asal_kampus, "Asal kampus")
        self.jurusan = self._validasi_teks(jurusan, "Jurusan")
        self.tanggal_mulai_magang = self._validasi_teks(
            tanggal_mulai_magang,
            "Tanggal mulai magang"
        )
        self.tanggal_selesai_magang = self._validasi_teks(
            tanggal_selesai_magang,
            "Tanggal selesai magang"
        )
        self.durasi_magang_bulan = self._validasi_bilangan_bulat(
            durasi_magang_bulan,
            "Durasi magang bulan"
        )
        self.uang_saku = self._validasi_nominal(uang_saku, "Uang saku")
        self.bonus_magang = self._validasi_nominal(bonus_magang, "Bonus magang")
        self.potongan_absensi = self._validasi_nominal(
            potongan_absensi,
            "Potongan absensi"
        )

    def _validasi_bilangan_bulat(self, nilai: int, nama_field: str) -> int:
        if not isinstance(nilai, int):
            raise TypeError(f"{nama_field} harus berupa bilangan bulat.")

        if nilai < 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai negatif.")

        return nilai

    def hitung_total_pendapatan(self) -> float:
        return self.uang_saku + self.bonus_magang

    def hitung_total_potongan(self) -> float:
        return self.potongan_absensi

    def hitung_gaji(self) -> float:
        return self.hitung_total_pendapatan() - self.hitung_total_potongan()

    def ubah_data_kampus(self, asal_kampus: str, jurusan: str) -> None:
        self.asal_kampus = self._validasi_teks(asal_kampus, "Asal kampus")
        self.jurusan = self._validasi_teks(jurusan, "Jurusan")

    def ubah_periode_magang(
        self,
        tanggal_mulai: str,
        tanggal_selesai: str,
        durasi_bulan: int
    ) -> None:
        self.tanggal_mulai_magang = self._validasi_teks(
            tanggal_mulai,
            "Tanggal mulai magang"
        )
        self.tanggal_selesai_magang = self._validasi_teks(
            tanggal_selesai,
            "Tanggal selesai magang"
        )
        self.durasi_magang_bulan = self._validasi_bilangan_bulat(
            durasi_bulan,
            "Durasi magang bulan"
        )

    def ubah_uang_saku(self, nominal: float) -> None:
        self.uang_saku = self._validasi_nominal(nominal, "Uang saku")

    def ubah_bonus_magang(self, nominal: float) -> None:
        self.bonus_magang = self._validasi_nominal(nominal, "Bonus magang")

    def ubah_potongan_absensi(self, nominal: float) -> None:
        self.potongan_absensi = self._validasi_nominal(
            nominal,
            "Potongan absensi"
        )

    def tampilkan_info(self) -> str:
        return (
            f"{super().tampilkan_info()}\n"
            f"Asal Kampus     : {self.asal_kampus}\n"
            f"Jurusan         : {self.jurusan}\n"
            f"Mulai Magang    : {self.tanggal_mulai_magang}\n"
            f"Selesai Magang  : {self.tanggal_selesai_magang}\n"
            f"Durasi Magang   : {self.durasi_magang_bulan} bulan\n"
            f"Uang Saku       : {self.uang_saku:,.0f}\n"
            f"Bonus Magang    : {self.bonus_magang:,.0f}\n"
            f"Potongan Absen  : {self.potongan_absensi:,.0f}\n"
            f"Total Gaji      : {self.hitung_gaji():,.0f}"
        )

    def to_dict(self) -> Dict:
        data = super().to_dict()
        data.update({
            "asal_kampus": self.asal_kampus,
            "jurusan": self.jurusan,
            "tanggal_mulai_magang": self.tanggal_mulai_magang,
            "tanggal_selesai_magang": self.tanggal_selesai_magang,
            "durasi_magang_bulan": self.durasi_magang_bulan,
            "uang_saku": self.uang_saku,
            "bonus_magang": self.bonus_magang,
            "potongan_absensi": self.potongan_absensi,
            "total_gaji": self.hitung_gaji()
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict) -> "KaryawanMagang":
        return cls(
            id_pengguna=data.get("id_pengguna", ""),
            nama=data.get("nama", ""),
            username=data.get("username", ""),
            password=data.get("password", ""),
            id_karyawan=data.get("id_karyawan", ""),
            jabatan=data.get("jabatan", "Intern"),
            departemen=data.get("departemen", ""),
            gaji_pokok=data.get("gaji_pokok", 0),
            email=data.get("email", "-"),
            no_telepon=data.get("no_telepon", "-"),
            status_aktif=data.get("status_aktif", True),
            alamat=data.get("alamat", "-"),
            tanggal_masuk=data.get("tanggal_masuk", "-"),
            asal_kampus=data.get("asal_kampus", "-"),
            jurusan=data.get("jurusan", "-"),
            tanggal_mulai_magang=data.get("tanggal_mulai_magang", "-"),
            tanggal_selesai_magang=data.get("tanggal_selesai_magang", "-"),
            durasi_magang_bulan=data.get("durasi_magang_bulan", 0),
            uang_saku=data.get("uang_saku", 0),
            bonus_magang=data.get("bonus_magang", 0),
            potongan_absensi=data.get("potongan_absensi", 0)
        )

    def __str__(self) -> str:
        return f"{self.nama} - Karyawan Magang"

    def __repr__(self) -> str:
        return (
            f"KaryawanMagang("
            f"id_karyawan='{self.id_karyawan}', "
            f"nama='{self.nama}', "
            f"asal_kampus='{self.asal_kampus}', "
            f"jurusan='{self.jurusan}'"
            f")"
        )