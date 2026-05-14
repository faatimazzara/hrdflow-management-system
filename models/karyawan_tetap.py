from typing import Dict
from models.karyawan import Karyawan


class KaryawanTetap(Karyawan):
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
        tunjangan_jabatan: float = 0,
        tunjangan_transport: float = 0,
        tunjangan_makan: float = 0,
        bonus_kinerja: float = 0,
        potongan_bpjs: float = 0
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
            jenis_karyawan=Karyawan.JENIS_TETAP,
            email=email,
            no_telepon=no_telepon,
            status_aktif=status_aktif,
            alamat=alamat,
            tanggal_masuk=tanggal_masuk
        )

        self.tunjangan_jabatan = self._validasi_nominal(tunjangan_jabatan, "Tunjangan jabatan")
        self.tunjangan_transport = self._validasi_nominal(tunjangan_transport, "Tunjangan transport")
        self.tunjangan_makan = self._validasi_nominal(tunjangan_makan, "Tunjangan makan")
        self.bonus_kinerja = self._validasi_nominal(bonus_kinerja, "Bonus kinerja")
        self.potongan_bpjs = self._validasi_nominal(potongan_bpjs, "Potongan BPJS")

    def hitung_total_tunjangan(self) -> float:
        return (
            self.tunjangan_jabatan
            + self.tunjangan_transport
            + self.tunjangan_makan
        )

    def hitung_total_potongan(self) -> float:
        return self.potongan_bpjs

    def hitung_gaji(self) -> float:
        return (
            self.gaji_pokok
            + self.hitung_total_tunjangan()
            + self.bonus_kinerja
            - self.hitung_total_potongan()
        )

    def ubah_tunjangan_jabatan(self, nominal: float) -> None:
        self.tunjangan_jabatan = self._validasi_nominal(nominal, "Tunjangan jabatan")

    def ubah_tunjangan_transport(self, nominal: float) -> None:
        self.tunjangan_transport = self._validasi_nominal(nominal, "Tunjangan transport")

    def ubah_tunjangan_makan(self, nominal: float) -> None:
        self.tunjangan_makan = self._validasi_nominal(nominal, "Tunjangan makan")

    def ubah_bonus_kinerja(self, nominal: float) -> None:
        self.bonus_kinerja = self._validasi_nominal(nominal, "Bonus kinerja")

    def ubah_potongan_bpjs(self, nominal: float) -> None:
        self.potongan_bpjs = self._validasi_nominal(nominal, "Potongan BPJS")

    def tampilkan_info(self) -> str:
        return (
            f"{super().tampilkan_info()}\n"
            f"Tunj. Jabatan : {self.tunjangan_jabatan:,.0f}\n"
            f"Tunj. Transport: {self.tunjangan_transport:,.0f}\n"
            f"Tunj. Makan   : {self.tunjangan_makan:,.0f}\n"
            f"Bonus Kinerja : {self.bonus_kinerja:,.0f}\n"
            f"Potongan BPJS : {self.potongan_bpjs:,.0f}\n"
            f"Total Gaji    : {self.hitung_gaji():,.0f}"
        )

    def to_dict(self) -> Dict:
        data = super().to_dict()
        data.update({
            "tunjangan_jabatan": self.tunjangan_jabatan,
            "tunjangan_transport": self.tunjangan_transport,
            "tunjangan_makan": self.tunjangan_makan,
            "bonus_kinerja": self.bonus_kinerja,
            "potongan_bpjs": self.potongan_bpjs,
            "total_gaji": self.hitung_gaji()
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict) -> "KaryawanTetap":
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
            tunjangan_jabatan=data.get("tunjangan_jabatan", 0),
            tunjangan_transport=data.get("tunjangan_transport", 0),
            tunjangan_makan=data.get("tunjangan_makan", 0),
            bonus_kinerja=data.get("bonus_kinerja", 0),
            potongan_bpjs=data.get("potongan_bpjs", 0)
        )

    def __str__(self) -> str:
        return f"{self.nama} - Karyawan Tetap"

    def __repr__(self) -> str:
        return (
            f"KaryawanTetap("
            f"id_karyawan='{self.id_karyawan}', "
            f"nama='{self.nama}', "
            f"jabatan='{self.jabatan}', "
            f"departemen='{self.departemen}'"
            f")"
        )