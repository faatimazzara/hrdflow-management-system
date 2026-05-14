from typing import Dict


class Pengguna:
    ROLE_ADMIN_HRD = "Admin HRD"
    ROLE_MANAJER = "Manajer"
    ROLE_KARYAWAN = "Karyawan"

    ROLE_VALID = [
        ROLE_ADMIN_HRD,
        ROLE_MANAJER,
        ROLE_KARYAWAN
    ]

    def __init__(
        self,
        id_pengguna: str,
        nama: str,
        username: str,
        password: str,
        role: str,
        email: str = "-",
        no_telepon: str = "-",
        status_aktif: bool = True
    ) -> None:
        self.id_pengguna = self._validasi_teks(id_pengguna, "ID pengguna")
        self.nama = self._validasi_teks(nama, "Nama")
        self.username = self._validasi_teks(username, "Username")
        self.password = self._validasi_teks(password, "Password")
        self.role = self._validasi_role(role)
        self.email = email.strip() if isinstance(email, str) and email.strip() else "-"
        self.no_telepon = no_telepon.strip() if isinstance(no_telepon, str) and no_telepon.strip() else "-"
        self.status_aktif = bool(status_aktif)

    def _validasi_teks(self, nilai: str, nama_field: str) -> str:
        if not isinstance(nilai, str):
            raise TypeError(f"{nama_field} harus berupa teks.")

        nilai = nilai.strip()

        if not nilai:
            raise ValueError(f"{nama_field} tidak boleh kosong.")

        return nilai

    def _validasi_role(self, role: str) -> str:
        role = self._validasi_teks(role, "Role")

        if role not in self.ROLE_VALID:
            raise ValueError(
                f"Role tidak valid. Pilih salah satu: {', '.join(self.ROLE_VALID)}"
            )

        return role

    def login(self, username: str, password: str) -> bool:
        if not self.status_aktif:
            return False

        return self.username == username and self.password == password

    def ubah_password(self, password_lama: str, password_baru: str) -> bool:
        if password_lama != self.password:
            return False

        self.password = self._validasi_teks(password_baru, "Password baru")
        return True

    def aktifkan_akun(self) -> None:
        self.status_aktif = True

    def nonaktifkan_akun(self) -> None:
        self.status_aktif = False

    def tampilkan_info(self) -> str:
        status = "Aktif" if self.status_aktif else "Nonaktif"

        return (
            f"ID Pengguna : {self.id_pengguna}\n"
            f"Nama        : {self.nama}\n"
            f"Username    : {self.username}\n"
            f"Role        : {self.role}\n"
            f"Email       : {self.email}\n"
            f"No. Telepon : {self.no_telepon}\n"
            f"Status      : {status}"
        )

    def get_role(self) -> str:
        return self.role

    def is_admin_hrd(self) -> bool:
        return self.role == self.ROLE_ADMIN_HRD

    def is_manajer(self) -> bool:
        return self.role == self.ROLE_MANAJER

    def is_karyawan(self) -> bool:
        return self.role == self.ROLE_KARYAWAN

    def to_dict(self) -> Dict:
        return {
            "id_pengguna": self.id_pengguna,
            "nama": self.nama,
            "username": self.username,
            "password": self.password,
            "role": self.role,
            "email": self.email,
            "no_telepon": self.no_telepon,
            "status_aktif": self.status_aktif
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Pengguna":
        return cls(
            id_pengguna=data.get("id_pengguna", ""),
            nama=data.get("nama", ""),
            username=data.get("username", ""),
            password=data.get("password", ""),
            role=data.get("role", ""),
            email=data.get("email", "-"),
            no_telepon=data.get("no_telepon", "-"),
            status_aktif=data.get("status_aktif", True)
        )

    def __str__(self) -> str:
        return f"{self.nama} - {self.role}"

    def __repr__(self) -> str:
        return (
            f"Pengguna("
            f"id_pengguna='{self.id_pengguna}', "
            f"nama='{self.nama}', "
            f"username='{self.username}', "
            f"role='{self.role}', "
            f"status_aktif={self.status_aktif}"
            f")"
        )