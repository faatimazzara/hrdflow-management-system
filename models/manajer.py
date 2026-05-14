from typing import Dict, List
from models.pengguna import Pengguna


class Manajer(Pengguna):
    AKSES_DEFAULT = [
        "lihat_data_karyawan",
        "lihat_laporan_absensi",
        "lihat_laporan_lembur",
        "lihat_laporan_payroll",
        "lihat_statistik_hrd"
    ]

    def __init__(
        self,
        id_pengguna: str,
        nama: str,
        username: str,
        password: str,
        email: str = "-",
        no_telepon: str = "-",
        status_aktif: bool = True,
        departemen: str = "-",
        hak_akses: List[str] | None = None
    ) -> None:
        super().__init__(
            id_pengguna=id_pengguna,
            nama=nama,
            username=username,
            password=password,
            role=Pengguna.ROLE_MANAJER,
            email=email,
            no_telepon=no_telepon,
            status_aktif=status_aktif
        )

        self.departemen = self._validasi_teks(departemen, "Departemen")
        self.hak_akses = hak_akses if hak_akses is not None else self.AKSES_DEFAULT.copy()

    def memiliki_akses(self, nama_akses: str) -> bool:
        return nama_akses in self.hak_akses and self.status_aktif

    def lihat_data_karyawan(self) -> bool:
        return self.memiliki_akses("lihat_data_karyawan")

    def lihat_laporan_absensi(self) -> bool:
        return self.memiliki_akses("lihat_laporan_absensi")

    def lihat_laporan_lembur(self) -> bool:
        return self.memiliki_akses("lihat_laporan_lembur")

    def lihat_laporan_payroll(self) -> bool:
        return self.memiliki_akses("lihat_laporan_payroll")

    def lihat_statistik_hrd(self) -> bool:
        return self.memiliki_akses("lihat_statistik_hrd")

    def tambah_akses(self, nama_akses: str) -> bool:
        nama_akses = self._validasi_teks(nama_akses, "Nama akses")

        if nama_akses in self.hak_akses:
            return False

        self.hak_akses.append(nama_akses)
        return True

    def hapus_akses(self, nama_akses: str) -> bool:
        nama_akses = self._validasi_teks(nama_akses, "Nama akses")

        if nama_akses not in self.hak_akses:
            return False

        self.hak_akses.remove(nama_akses)
        return True

    def tampilkan_hak_akses(self) -> str:
        if not self.hak_akses:
            return "Belum ada hak akses."

        return "\n".join(
            f"{nomor}. {akses.replace('_', ' ').title()}"
            for nomor, akses in enumerate(self.hak_akses, start=1)
        )

    def tampilkan_info(self) -> str:
        return (
            f"{super().tampilkan_info()}\n"
            f"Departemen  : {self.departemen}\n"
            f"Hak Akses   : {', '.join(self.hak_akses)}"
        )

    def to_dict(self) -> Dict:
        data = super().to_dict()
        data.update({
            "departemen": self.departemen,
            "hak_akses": self.hak_akses
        })
        return data

    @classmethod
    def from_dict(cls, data: Dict) -> "Manajer":
        return cls(
            id_pengguna=data.get("id_pengguna", ""),
            nama=data.get("nama", ""),
            username=data.get("username", ""),
            password=data.get("password", ""),
            email=data.get("email", "-"),
            no_telepon=data.get("no_telepon", "-"),
            status_aktif=data.get("status_aktif", True),
            departemen=data.get("departemen", "-"),
            hak_akses=data.get("hak_akses", cls.AKSES_DEFAULT.copy())
        )

    def __str__(self) -> str:
        return f"{self.nama} - Manajer {self.departemen}"

    def __repr__(self) -> str:
        return (
            f"Manajer("
            f"id_pengguna='{self.id_pengguna}', "
            f"nama='{self.nama}', "
            f"username='{self.username}', "
            f"departemen='{self.departemen}'"
            f")"
        )