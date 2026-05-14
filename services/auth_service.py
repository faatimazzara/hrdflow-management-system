from typing import Dict, List, Optional

from models.pengguna import Pengguna
from models.admin_hrd import AdminHRD
from models.manajer import Manajer
from utils.password_hasher import PasswordHasher


class AuthService:
    def __init__(self, pengguna_repository) -> None:
        self.pengguna_repository = pengguna_repository
        self.user_aktif: Optional[Pengguna] = None

    def ambil_semua_pengguna(self) -> List[Dict]:
        return self.pengguna_repository.ambil_semua_pengguna()

    def cari_pengguna_by_username(self, username: str) -> Optional[Dict]:
        username = username.strip()

        for pengguna in self.ambil_semua_pengguna():
            if pengguna.get("username") == username:
                return pengguna

        return None

    def cari_pengguna_by_id(self, id_pengguna: str) -> Optional[Dict]:
        id_pengguna = id_pengguna.strip()

        for pengguna in self.ambil_semua_pengguna():
            if pengguna.get("id_pengguna") == id_pengguna:
                return pengguna

        return None

    def username_sudah_digunakan(self, username: str) -> bool:
        return self.cari_pengguna_by_username(username) is not None

    def buat_objek_pengguna(self, data: Dict) -> Pengguna:
        role = data.get("role", "")

        if role == Pengguna.ROLE_ADMIN_HRD:
            return AdminHRD.from_dict(data)

        if role == Pengguna.ROLE_MANAJER:
            return Manajer.from_dict(data)

        return Pengguna.from_dict(data)

    def login(self, username: str, password: str) -> Optional[Pengguna]:
        data_pengguna = self.cari_pengguna_by_username(username)

        if data_pengguna is None:
            return None

        if not data_pengguna.get("status_aktif", True):
            return None

        password_tersimpan = data_pengguna.get("password", "")

        if not PasswordHasher.cek_password(password, password_tersimpan):
            return None

        pengguna = self.buat_objek_pengguna(data_pengguna)
        self.user_aktif = pengguna
        return pengguna

    def logout(self) -> None:
        self.user_aktif = None

    def sudah_login(self) -> bool:
        return self.user_aktif is not None

    def get_user_aktif(self) -> Optional[Pengguna]:
        return self.user_aktif

    def get_role_user_aktif(self) -> Optional[str]:
        if self.user_aktif is None:
            return None

        return self.user_aktif.get_role()

    def validasi_role(self, role_diizinkan: List[str]) -> bool:
        if self.user_aktif is None:
            return False

        return self.user_aktif.get_role() in role_diizinkan

    def is_admin_hrd(self) -> bool:
        return (
            self.user_aktif is not None
            and self.user_aktif.get_role() == Pengguna.ROLE_ADMIN_HRD
        )

    def is_manajer(self) -> bool:
        return (
            self.user_aktif is not None
            and self.user_aktif.get_role() == Pengguna.ROLE_MANAJER
        )

    def is_karyawan(self) -> bool:
        return (
            self.user_aktif is not None
            and self.user_aktif.get_role() == Pengguna.ROLE_KARYAWAN
        )

    def tambah_pengguna(self, pengguna: Pengguna) -> bool:
        if self.cari_pengguna_by_id(pengguna.id_pengguna) is not None:
            return False

        if self.username_sudah_digunakan(pengguna.username):
            return False

        data_pengguna = pengguna.to_dict()
        data_pengguna["password"] = PasswordHasher.pastikan_hash(
            data_pengguna["password"]
        )

        self.pengguna_repository.tambah_pengguna(data_pengguna)
        return True

    def ubah_password(
        self,
        id_pengguna: str,
        password_lama: str,
        password_baru: str
    ) -> bool:
        data_pengguna = self.cari_pengguna_by_id(id_pengguna)

        if data_pengguna is None:
            return False

        password_tersimpan = data_pengguna.get("password", "")

        if not PasswordHasher.cek_password(password_lama, password_tersimpan):
            return False

        data_pengguna["password"] = PasswordHasher.hash_password(password_baru)

        self.pengguna_repository.ubah_pengguna(
            id_pengguna,
            data_pengguna
        )

        if self.user_aktif and self.user_aktif.id_pengguna == id_pengguna:
            self.user_aktif = self.buat_objek_pengguna(data_pengguna)

        return True

    def aktifkan_pengguna(self, id_pengguna: str) -> bool:
        data_pengguna = self.cari_pengguna_by_id(id_pengguna)

        if data_pengguna is None:
            return False

        data_pengguna["status_aktif"] = True
        self.pengguna_repository.ubah_pengguna(id_pengguna, data_pengguna)
        return True

    def nonaktifkan_pengguna(self, id_pengguna: str) -> bool:
        data_pengguna = self.cari_pengguna_by_id(id_pengguna)

        if data_pengguna is None:
            return False

        data_pengguna["status_aktif"] = False
        self.pengguna_repository.ubah_pengguna(id_pengguna, data_pengguna)

        if self.user_aktif and self.user_aktif.id_pengguna == id_pengguna:
            self.logout()

        return True

    def ambil_pengguna_by_role(self, role: str) -> List[Dict]:
        return [
            pengguna
            for pengguna in self.ambil_semua_pengguna()
            if pengguna.get("role") == role
        ]

    def hitung_pengguna_by_role(self) -> Dict[str, int]:
        hasil = {
            Pengguna.ROLE_ADMIN_HRD: 0,
            Pengguna.ROLE_MANAJER: 0,
            Pengguna.ROLE_KARYAWAN: 0
        }

        for pengguna in self.ambil_semua_pengguna():
            role = pengguna.get("role")

            if role in hasil:
                hasil[role] += 1

        return hasil