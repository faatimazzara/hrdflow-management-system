from typing import Dict
from models.karyawan import Karyawan


class KaryawanKontrak(Karyawan):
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
        email: str = "-",
        no_telepon: str = "-",
        status_aktif: bool = True,
        alamat: str = "-",
        tanggal_masuk: str = "-",
        tanggal_mulai_kontrak: str = "-",
        tanggal_selesai_kontrak: str = "-",
        durasi_kontrak_bulan: int = 0,
        insentif_proyek: float = 0,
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
            jenis_karyawan=Karyawan.JENIS_KONTRAK,
            email=email,
            no_telepon=no_telepon,
            status_aktif=status_aktif,
            alamat=alamat,
            tanggal_masuk=tanggal_masuk
        )

        self.tanggal_mulai_kontrak = self._validasi_teks(
            tanggal_mulai_kontrak,
            "Tanggal mulai kontrak"
        )
        self.tanggal_selesai_kontrak = self._validasi_teks(
            tanggal_selesai_kontrak,
            "Tanggal selesai kontrak"
        )
        self.durasi_kontrak_bulan = self._validasi_bilangan_bulat(
            durasi_kontrak_bulan,
            "Durasi kontrak bulan"
        )
        self.insentif_proyek = self._validasi_nominal(
            insentif_proyek,
            "Insentif proyek"
        )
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

    def hitung_total_pendapatan_tambahan(self) -> float:
        return self.insentif_proyek

    def hitung_total_potongan(self) -> float:
        return self.potongan_absensi

    def hitung_gaji(self) -> float:
        return (
            self.gaji_pokok
            + self.hitung_total_pendapatan_tambahan()
            - self.hitung_total_potongan()
        )

    def ubah_periode_kontrak(
        self,
        tanggal_mulai: str,
        tanggal_selesai: str,
        durasi_bulan: int
    ) -> None:
        self.tanggal_mulai_kontrak = self._validasi_teks(
            tanggal_mulai,
            "Tanggal mulai kontrak"
        )
        self.tanggal_selesai_kontrak = self._validasi_teks(
            tanggal_selesai,
            "Tanggal selesai kontrak"
        )
        self.durasi_kontrak_bulan = self._validasi_bilangan_bulat(
            durasi_bulan,
            "Durasi kontrak bulan"
        )

    def ubah_insentif_proyek(self, nominal: float) -> None:
        self.insentif_proyek = self._validasi_nominal(
            nominal,
            "Insentif proyek"
        )

    def ubah_potongan_absensi(self, nominal: float) -> None:
        self.potongan_absensi = self._validasi_nominal(
            nominal,
            "Potongan absensi"
        )

    def tampilkan_info(self) -> str:
        return (
            f"{super().tampilkan_info()}\n"
            f"Mulai Kontrak   : {self.tanggal_mulai_kontrak}\n"
            f"Selesai Kontrak : {self.tanggal_selesai_kontrak}\n"
            f"Durasi Kontrak  : {self.durasi_kontrak_bulan} bulan\n"
            f"Insentif Proyek : {self.insentif_proyek:,.0f}\n"
            f"Potongan Absen  : {self.potongan_absensi:,.0f}\n"
            f"Total Gaji      : {self.hitung_gaji():,.0f}"
        )

    def to_dict(self) -> Dict:
        data = super().to_dict()
        data.update({
            "tanggal_mulai_kontrak": self.tanggal_mulai_kontrak,
            "tanggal_selesai_kontrak": self.tanggal_selesai_kontrak,
            "durasi_kontrak_bulan": self.durasi_kontrak_bulan,
            "insentif_proyek": self.insentif_proyek,
            "potongan_absensi": self.potongan_absensi,
            "total_gaji": self.hitung_gaji()
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict) -> "KaryawanKontrak":
        return cls(
            id_pengguna=data.get("id_pengguna", ""),
            nama=data.get("nama", ""),
            username=data.get("username", ""),
            password=data.get("password", ""),
            id_karyawan=data.get("id_karyawan", ""),
            jabatan=data.get("jabatan", ""),
            departemen=data.get("departemen", ""),
            gaji_pokok=data.get("gaji_pokok", 0),
            email=data.get("email", "-"),
            no_telepon=data.get("no_telepon", "-"),
            status_aktif=data.get("status_aktif", True),
            alamat=data.get("alamat", "-"),
            tanggal_masuk=data.get("tanggal_masuk", "-"),
            tanggal_mulai_kontrak=data.get("tanggal_mulai_kontrak", "-"),
            tanggal_selesai_kontrak=data.get("tanggal_selesai_kontrak", "-"),
            durasi_kontrak_bulan=data.get("durasi_kontrak_bulan", 0),
            insentif_proyek=data.get("insentif_proyek", 0),
            potongan_absensi=data.get("potongan_absensi", 0)
        )

    def __str__(self) -> str:
        return f"{self.nama} - Karyawan Kontrak"

    def __repr__(self) -> str:
        return (
            f"KaryawanKontrak("
            f"id_karyawan='{self.id_karyawan}', "
            f"nama='{self.nama}', "
            f"jabatan='{self.jabatan}', "
            f"departemen='{self.departemen}', "
            f"durasi_kontrak_bulan={self.durasi_kontrak_bulan}"
            f")"
        )