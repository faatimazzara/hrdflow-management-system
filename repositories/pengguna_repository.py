from typing import Dict, List, Optional

from repositories.json_repository import JsonRepository


class PenggunaRepository(JsonRepository):
    def __init__(self, file_path: str = "data/pengguna.json") -> None:
        super().__init__(file_path)

    def ambil_semua_pengguna(self) -> List[Dict]:
        return self.baca_data()

    def cari_pengguna_by_id(self, id_pengguna: str) -> Optional[Dict]:
        return self.cari_data_by_field("id_pengguna", id_pengguna)

    def cari_pengguna_by_username(self, username: str) -> Optional[Dict]:
        return self.cari_data_by_field("username", username)

    def cari_pengguna_by_role(self, role: str) -> List[Dict]:
        return self.filter_data_by_field("role", role)

    def tambah_pengguna(self, data_pengguna: Dict) -> None:
        self.tambah_data(data_pengguna)

    def ubah_pengguna(self, id_pengguna: str, data_baru: Dict) -> bool:
        return self.ubah_data_by_field(
            "id_pengguna",
            id_pengguna,
            data_baru
        )

    def hapus_pengguna(self, id_pengguna: str) -> bool:
        return self.hapus_data_by_field("id_pengguna", id_pengguna)

    def username_sudah_ada(self, username: str) -> bool:
        return self.data_sudah_ada("username", username)

    def id_pengguna_sudah_ada(self, id_pengguna: str) -> bool:
        return self.data_sudah_ada("id_pengguna", id_pengguna)

    def ambil_pengguna_aktif(self) -> List[Dict]:
        return [
            pengguna
            for pengguna in self.ambil_semua_pengguna()
            if pengguna.get("status_aktif", True)
        ]

    def ambil_pengguna_nonaktif(self) -> List[Dict]:
        return [
            pengguna
            for pengguna in self.ambil_semua_pengguna()
            if not pengguna.get("status_aktif", True)
        ]