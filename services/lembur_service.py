from typing import Dict, List, Optional

from models.lembur import Lembur


class LemburService:
    def __init__(self, lembur_repository, karyawan_repository=None) -> None:
        self.lembur_repository = lembur_repository
        self.karyawan_repository = karyawan_repository

    def ambil_semua_lembur(self) -> List[Dict]:
        return self.lembur_repository.ambil_semua_lembur()

    def ambil_semua_objek_lembur(self) -> List[Lembur]:
        return [
            Lembur.from_dict(data)
            for data in self.ambil_semua_lembur()
        ]

    def cari_lembur_by_id(self, id_lembur: str) -> Optional[Dict]:
        id_lembur = id_lembur.strip()

        for lembur in self.ambil_semua_lembur():
            if lembur.get("id_lembur") == id_lembur:
                return lembur

        return None

    def cari_lembur_by_karyawan(self, id_karyawan: str) -> List[Dict]:
        id_karyawan = id_karyawan.strip()

        return [
            lembur
            for lembur in self.ambil_semua_lembur()
            if lembur.get("id_karyawan") == id_karyawan
        ]

    def cari_lembur_by_tanggal(self, tanggal: str) -> List[Dict]:
        tanggal = tanggal.strip()

        return [
            lembur
            for lembur in self.ambil_semua_lembur()
            if lembur.get("tanggal") == tanggal
        ]

    def id_lembur_sudah_digunakan(self, id_lembur: str) -> bool:
        return self.cari_lembur_by_id(id_lembur) is not None

    def karyawan_tersedia(self, id_karyawan: str) -> bool:
        if self.karyawan_repository is None:
            return True

        for karyawan in self.karyawan_repository.ambil_semua_karyawan():
            if karyawan.get("id_karyawan") == id_karyawan:
                return True

        return False

    def tambah_lembur(self, lembur: Lembur) -> bool:
        if self.id_lembur_sudah_digunakan(lembur.id_lembur):
            return False

        if not self.karyawan_tersedia(lembur.id_karyawan):
            return False

        self.lembur_repository.tambah_lembur(lembur.to_dict())
        return True

    def ubah_lembur(self, id_lembur: str, data_baru: Dict) -> bool:
        data_lama = self.cari_lembur_by_id(id_lembur)

        if data_lama is None:
            return False

        data_lama.update(data_baru)
        objek_lembur = Lembur.from_dict(data_lama)

        self.lembur_repository.ubah_lembur(
            id_lembur,
            objek_lembur.to_dict()
        )
        return True

    def hapus_lembur(self, id_lembur: str) -> bool:
        if self.cari_lembur_by_id(id_lembur) is None:
            return False

        self.lembur_repository.hapus_lembur(id_lembur)
        return True

    def setujui_lembur(self, id_lembur: str, keterangan: str = "Lembur disetujui.") -> bool:
        data_lembur = self.cari_lembur_by_id(id_lembur)

        if data_lembur is None:
            return False

        objek_lembur = Lembur.from_dict(data_lembur)
        objek_lembur.setujui_lembur(keterangan)

        self.lembur_repository.ubah_lembur(
            id_lembur,
            objek_lembur.to_dict()
        )
        return True

    def tolak_lembur(self, id_lembur: str, keterangan: str = "Lembur ditolak.") -> bool:
        data_lembur = self.cari_lembur_by_id(id_lembur)

        if data_lembur is None:
            return False

        objek_lembur = Lembur.from_dict(data_lembur)
        objek_lembur.tolak_lembur(keterangan)

        self.lembur_repository.ubah_lembur(
            id_lembur,
            objek_lembur.to_dict()
        )
        return True

    def hitung_total_jam_lembur(self, id_karyawan: str) -> float:
        total = 0

        for data in self.cari_lembur_by_karyawan(id_karyawan):
            lembur = Lembur.from_dict(data)

            if lembur.status == Lembur.STATUS_DISETUJUI:
                total += lembur.jumlah_jam

        return total

    def hitung_total_uang_lembur(self, id_karyawan: str) -> float:
        total = 0

        for data in self.cari_lembur_by_karyawan(id_karyawan):
            lembur = Lembur.from_dict(data)
            total += lembur.hitung_uang_lembur()

        return total

    def hitung_total_semua_uang_lembur(self) -> float:
        total = 0

        for lembur in self.ambil_semua_objek_lembur():
            total += lembur.hitung_uang_lembur()

        return total

    def filter_lembur_by_status(self, status: str) -> List[Dict]:
        return [
            lembur
            for lembur in self.ambil_semua_lembur()
            if lembur.get("status") == status
        ]

    def rekap_lembur_by_status(self) -> Dict[str, int]:
        rekap = {
            Lembur.STATUS_DIAJUKAN: 0,
            Lembur.STATUS_DISETUJUI: 0,
            Lembur.STATUS_DITOLAK: 0
        }

        for lembur in self.ambil_semua_lembur():
            status = lembur.get("status")

            if status in rekap:
                rekap[status] += 1

        return rekap

    def ringkasan_semua_lembur(self) -> List[str]:
        return [
            Lembur.from_dict(data).ringkasan_lembur()
            for data in self.ambil_semua_lembur()
        ]

    def ringkasan_lembur_karyawan(self, id_karyawan: str) -> List[str]:
        return [
            Lembur.from_dict(data).ringkasan_lembur()
            for data in self.cari_lembur_by_karyawan(id_karyawan)
        ]