from typing import Dict, List, Optional

from repositories.json_repository import JsonRepository


class AbsensiRepository(JsonRepository):
    def __init__(self, file_path: str = "data/absensi.json") -> None:
        super().__init__(file_path)

    def ambil_semua_absensi(self) -> List[Dict]:
        return self.baca_data()

    def cari_absensi_by_id(self, id_absensi: str) -> Optional[Dict]:
        return self.cari_data_by_field("id_absensi", id_absensi)

    def cari_absensi_by_karyawan(self, id_karyawan: str) -> List[Dict]:
        return self.filter_data_by_field("id_karyawan", id_karyawan)

    def cari_absensi_by_tanggal(self, tanggal: str) -> List[Dict]:
        return self.filter_data_by_field("tanggal", tanggal)

    def cari_absensi_karyawan_by_tanggal(
        self,
        id_karyawan: str,
        tanggal: str
    ) -> Optional[Dict]:
        for absensi in self.ambil_semua_absensi():
            if (
                absensi.get("id_karyawan") == id_karyawan
                and absensi.get("tanggal") == tanggal
            ):
                return absensi

        return None

    def tambah_absensi(self, data_absensi: Dict) -> None:
        self.tambah_data(data_absensi)

    def ubah_absensi(self, id_absensi: str, data_baru: Dict) -> bool:
        return self.ubah_data_by_field(
            "id_absensi",
            id_absensi,
            data_baru
        )

    def hapus_absensi(self, id_absensi: str) -> bool:
        return self.hapus_data_by_field("id_absensi", id_absensi)

    def id_absensi_sudah_ada(self, id_absensi: str) -> bool:
        return self.data_sudah_ada("id_absensi", id_absensi)

    def hitung_total_absensi(self) -> int:
        return self.hitung_data()