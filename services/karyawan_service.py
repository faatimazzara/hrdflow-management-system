from typing import Dict, List, Optional

from models.karyawan import Karyawan
from models.karyawan_tetap import KaryawanTetap
from models.karyawan_kontrak import KaryawanKontrak
from models.karyawan_magang import KaryawanMagang
from utils.password_hasher import PasswordHasher


class KaryawanService:
    def __init__(self, karyawan_repository, pengguna_repository=None) -> None:
        self.karyawan_repository = karyawan_repository
        self.pengguna_repository = pengguna_repository

    def ambil_semua_karyawan(self) -> List[Dict]:
        return self.karyawan_repository.ambil_semua_karyawan()

    def ambil_semua_objek_karyawan(self) -> List[Karyawan]:
        return [
            self.buat_objek_karyawan(data)
            for data in self.ambil_semua_karyawan()
        ]

    def cari_karyawan_by_id(self, id_karyawan: str) -> Optional[Dict]:
        id_karyawan = id_karyawan.strip()

        for karyawan in self.ambil_semua_karyawan():
            if karyawan.get("id_karyawan") == id_karyawan:
                return karyawan

        return None

    def cari_karyawan_by_username(self, username: str) -> Optional[Dict]:
        username = username.strip()

        for karyawan in self.ambil_semua_karyawan():
            if karyawan.get("username") == username:
                return karyawan

        return None

    def cari_objek_karyawan_by_id(self, id_karyawan: str) -> Optional[Karyawan]:
        data_karyawan = self.cari_karyawan_by_id(id_karyawan)

        if data_karyawan is None:
            return None

        return self.buat_objek_karyawan(data_karyawan)

    def id_karyawan_sudah_digunakan(self, id_karyawan: str) -> bool:
        return self.cari_karyawan_by_id(id_karyawan) is not None

    def username_sudah_digunakan(self, username: str) -> bool:
        return self.cari_karyawan_by_username(username) is not None

    def buat_objek_karyawan(self, data: Dict) -> Karyawan:
        jenis = data.get("jenis_karyawan", "")

        if jenis == Karyawan.JENIS_TETAP:
            return KaryawanTetap.from_dict(data)

        if jenis == Karyawan.JENIS_KONTRAK:
            return KaryawanKontrak.from_dict(data)

        if jenis == Karyawan.JENIS_MAGANG:
            return KaryawanMagang.from_dict(data)

        return Karyawan.from_dict(data)

    def _hash_password_data(self, data: Dict) -> Dict:
        data_baru = data.copy()

        if "password" in data_baru:
            data_baru["password"] = PasswordHasher.pastikan_hash(
                data_baru["password"]
            )

        return data_baru

    def tambah_karyawan(self, karyawan: Karyawan) -> bool:
        if self.id_karyawan_sudah_digunakan(karyawan.id_karyawan):
            return False

        if self.username_sudah_digunakan(karyawan.username):
            return False

        data_karyawan = self._hash_password_data(karyawan.to_dict())

        self.karyawan_repository.tambah_karyawan(data_karyawan)

        if self.pengguna_repository is not None:
            self.pengguna_repository.tambah_pengguna(data_karyawan)

        return True

    def ubah_karyawan(self, id_karyawan: str, data_baru: Dict) -> bool:
        data_lama = self.cari_karyawan_by_id(id_karyawan)

        if data_lama is None:
            return False

        username_baru = data_baru.get("username")

        if username_baru and username_baru != data_lama.get("username"):
            if self.username_sudah_digunakan(username_baru):
                return False

        if "password" in data_baru:
            data_baru["password"] = PasswordHasher.hash_password(
                data_baru["password"]
            )

        data_lama.update(data_baru)
        objek_karyawan = self.buat_objek_karyawan(data_lama)

        data_final = self._hash_password_data(objek_karyawan.to_dict())

        self.karyawan_repository.ubah_karyawan(
            id_karyawan,
            data_final
        )

        if self.pengguna_repository is not None:
            self.pengguna_repository.ubah_pengguna(
                objek_karyawan.id_pengguna,
                data_final
            )

        return True

    def hapus_karyawan(self, id_karyawan: str) -> bool:
        data_karyawan = self.cari_karyawan_by_id(id_karyawan)

        if data_karyawan is None:
            return False

        self.karyawan_repository.hapus_karyawan(id_karyawan)

        if self.pengguna_repository is not None:
            self.pengguna_repository.hapus_pengguna(
                data_karyawan.get("id_pengguna", "")
            )

        return True

    def aktifkan_karyawan(self, id_karyawan: str) -> bool:
        return self.ubah_karyawan(id_karyawan, {"status_aktif": True})

    def nonaktifkan_karyawan(self, id_karyawan: str) -> bool:
        return self.ubah_karyawan(id_karyawan, {"status_aktif": False})

    def cari_karyawan_by_nama(self, keyword: str) -> List[Dict]:
        keyword = keyword.strip().lower()

        return [
            karyawan
            for karyawan in self.ambil_semua_karyawan()
            if keyword in karyawan.get("nama", "").lower()
        ]

    def filter_karyawan_by_jenis(self, jenis_karyawan: str) -> List[Dict]:
        return [
            karyawan
            for karyawan in self.ambil_semua_karyawan()
            if karyawan.get("jenis_karyawan") == jenis_karyawan
        ]

    def filter_karyawan_by_departemen(self, departemen: str) -> List[Dict]:
        departemen = departemen.strip().lower()

        return [
            karyawan
            for karyawan in self.ambil_semua_karyawan()
            if karyawan.get("departemen", "").lower() == departemen
        ]

    def ambil_karyawan_aktif(self) -> List[Dict]:
        return [
            karyawan
            for karyawan in self.ambil_semua_karyawan()
            if karyawan.get("status_aktif", True)
        ]

    def hitung_jumlah_karyawan(self) -> int:
        return len(self.ambil_semua_karyawan())

    def hitung_jumlah_karyawan_aktif(self) -> int:
        return len(self.ambil_karyawan_aktif())

    def hitung_jumlah_by_jenis(self) -> Dict[str, int]:
        hasil = {
            Karyawan.JENIS_TETAP: 0,
            Karyawan.JENIS_KONTRAK: 0,
            Karyawan.JENIS_MAGANG: 0
        }

        for karyawan in self.ambil_semua_karyawan():
            jenis = karyawan.get("jenis_karyawan")

            if jenis in hasil:
                hasil[jenis] += 1

        return hasil

    def hitung_jumlah_by_departemen(self) -> Dict[str, int]:
        hasil = {}

        for karyawan in self.ambil_semua_karyawan():
            departemen = karyawan.get("departemen", "-")

            if departemen not in hasil:
                hasil[departemen] = 0

            hasil[departemen] += 1

        return hasil

    def hitung_total_gaji_semua_karyawan(self) -> float:
        total = 0

        for karyawan in self.ambil_semua_objek_karyawan():
            total += karyawan.hitung_gaji()

        return total

    def ringkasan_semua_karyawan(self) -> List[str]:
        return [
            self.buat_objek_karyawan(data).ringkasan_karyawan()
            for data in self.ambil_semua_karyawan()
        ]