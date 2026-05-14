from typing import Dict, List, Optional

from repositories.json_repository import JsonRepository


class LemburRepository(JsonRepository):
    def __init__(self, file_path: str = "data/lembur.json") -> None:
        super().__init__(file_path)

    def ambil_semua_lembur(self) -> List[Dict]:
        return self.baca_data()

    def cari_lembur_by_id(self, id_lembur: str) -> Optional[Dict]:
        return self.cari_data_by_field("id_lembur", id_lembur)

    def cari_lembur_by_karyawan(self, id_karyawan: str) -> List[Dict]:
        return self.filter_data_by_field("id_karyawan", id_karyawan)

    def cari_lembur_by_tanggal(self, tanggal: str) -> List[Dict]:
        return self.filter_data_by_field("tanggal", tanggal)

    def cari_lembur_by_status(self, status: str) -> List[Dict]:
        return self.filter_data_by_field("status", status)

    def tambah_lembur(self, data_lembur: Dict) -> None:
        self.tambah_data(data_lembur)

    def ubah_lembur(self, id_lembur: str, data_baru: Dict) -> bool:
        return self.ubah_data_by_field(
            "id_lembur",
            id_lembur,
            data_baru
        )

    def hapus_lembur(self, id_lembur: str) -> bool:
        return self.hapus_data_by_field("id_lembur", id_lembur)

    def id_lembur_sudah_ada(self, id_lembur: str) -> bool:
        return self.data_sudah_ada("id_lembur", id_lembur)

    def hitung_total_lembur(self) -> int:
        return self.hitung_data()