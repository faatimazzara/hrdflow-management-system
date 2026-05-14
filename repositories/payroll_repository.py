from typing import Dict, List, Optional

from repositories.json_repository import JsonRepository


class PayrollRepository(JsonRepository):
    def __init__(self, file_path: str = "data/payroll.json") -> None:
        super().__init__(file_path)

    def ambil_semua_payroll(self) -> List[Dict]:
        return self.baca_data()

    def cari_payroll_by_id(self, id_payroll: str) -> Optional[Dict]:
        return self.cari_data_by_field("id_payroll", id_payroll)

    def cari_payroll_by_karyawan(self, id_karyawan: str) -> List[Dict]:
        return self.filter_data_by_field("id_karyawan", id_karyawan)

    def cari_payroll_by_status(self, status: str) -> List[Dict]:
        return self.filter_data_by_field("status", status)

    def cari_payroll_by_periode(self, bulan: str, tahun: int) -> List[Dict]:
        hasil = []

        for payroll in self.ambil_semua_payroll():
            if payroll.get("bulan") == bulan and payroll.get("tahun") == tahun:
                hasil.append(payroll)

        return hasil

    def cari_payroll_karyawan_by_periode(
        self,
        id_karyawan: str,
        bulan: str,
        tahun: int
    ) -> Optional[Dict]:
        for payroll in self.ambil_semua_payroll():
            if (
                payroll.get("id_karyawan") == id_karyawan
                and payroll.get("bulan") == bulan
                and payroll.get("tahun") == tahun
            ):
                return payroll

        return None

    def tambah_payroll(self, data_payroll: Dict) -> None:
        self.tambah_data(data_payroll)

    def ubah_payroll(self, id_payroll: str, data_baru: Dict) -> bool:
        return self.ubah_data_by_field(
            "id_payroll",
            id_payroll,
            data_baru
        )

    def hapus_payroll(self, id_payroll: str) -> bool:
        return self.hapus_data_by_field("id_payroll", id_payroll)

    def id_payroll_sudah_ada(self, id_payroll: str) -> bool:
        return self.data_sudah_ada("id_payroll", id_payroll)

    def hitung_total_payroll(self) -> int:
        return self.hitung_data()