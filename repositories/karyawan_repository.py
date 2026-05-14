from typing import Dict, List, Optional

from repositories.json_repository import JsonRepository


class KaryawanRepository(JsonRepository):
    def __init__(self, file_path: str = "data/karyawan.json") -> None:
        super().__init__(file_path)

    def ambil_semua_karyawan(self) -> List[Dict]:
        return self.baca_data()

    def cari_karyawan_by_id(self, id_karyawan: str) -> Optional[Dict]:
        return self.cari_data_by_field("id_karyawan", id_karyawan)

    def cari_karyawan_by_id_pengguna(self, id_pengguna: str) -> Optional[Dict]:
        return self.cari_data_by_field("id_pengguna", id_pengguna)

    def cari_karyawan_by_username(self, username: str) -> Optional[Dict]:
        return self.cari_data_by_field("username", username)

    def cari_karyawan_by_jenis(self, jenis_karyawan: str) -> List[Dict]:
        return self.filter_data_by_field("jenis_karyawan", jenis_karyawan)

    def cari_karyawan_by_departemen(self, departemen: str) -> List[Dict]:
        return self.filter_data_by_field("departemen", departemen)

    def tambah_karyawan(self, data_karyawan: Dict) -> None:
        self.tambah_data(data_karyawan)

    def ubah_karyawan(self, id_karyawan: str, data_baru: Dict) -> bool:
        return self.ubah_data_by_field(
            "id_karyawan",
            id_karyawan,
            data_baru
        )

    def hapus_karyawan(self, id_karyawan: str) -> bool:
        return self.hapus_data_by_field("id_karyawan", id_karyawan)

    def id_karyawan_sudah_ada(self, id_karyawan: str) -> bool:
        return self.data_sudah_ada("id_karyawan", id_karyawan)

    def username_sudah_ada(self, username: str) -> bool:
        return self.data_sudah_ada("username", username)

    def ambil_karyawan_aktif(self) -> List[Dict]:
        return [
            karyawan
            for karyawan in self.ambil_semua_karyawan()
            if karyawan.get("status_aktif", True)
        ]

    def ambil_karyawan_nonaktif(self) -> List[Dict]:
        return [
            karyawan
            for karyawan in self.ambil_semua_karyawan()
            if not karyawan.get("status_aktif", True)
        ]