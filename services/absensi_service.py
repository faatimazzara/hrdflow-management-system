from typing import Dict, List, Optional

from models.absensi import Absensi


class AbsensiService:
    def __init__(self, absensi_repository, karyawan_repository=None) -> None:
        self.absensi_repository = absensi_repository
        self.karyawan_repository = karyawan_repository

    def ambil_semua_absensi(self) -> List[Dict]:
        return self.absensi_repository.ambil_semua_absensi()

    def ambil_semua_objek_absensi(self) -> List[Absensi]:
        return [
            Absensi.from_dict(data)
            for data in self.ambil_semua_absensi()
        ]

    def cari_absensi_by_id(self, id_absensi: str) -> Optional[Dict]:
        id_absensi = id_absensi.strip()

        for absensi in self.ambil_semua_absensi():
            if absensi.get("id_absensi") == id_absensi:
                return absensi

        return None

    def cari_absensi_by_karyawan(self, id_karyawan: str) -> List[Dict]:
        id_karyawan = id_karyawan.strip()

        return [
            absensi
            for absensi in self.ambil_semua_absensi()
            if absensi.get("id_karyawan") == id_karyawan
        ]

    def cari_absensi_by_tanggal(self, tanggal: str) -> List[Dict]:
        tanggal = tanggal.strip()

        return [
            absensi
            for absensi in self.ambil_semua_absensi()
            if absensi.get("tanggal") == tanggal
        ]

    def cari_absensi_karyawan_by_tanggal(
        self,
        id_karyawan: str,
        tanggal: str
    ) -> Optional[Dict]:
        id_karyawan = id_karyawan.strip()
        tanggal = tanggal.strip()

        for absensi in self.ambil_semua_absensi():
            if (
                absensi.get("id_karyawan") == id_karyawan
                and absensi.get("tanggal") == tanggal
            ):
                return absensi

        return None

    def id_absensi_sudah_digunakan(self, id_absensi: str) -> bool:
        return self.cari_absensi_by_id(id_absensi) is not None

    def karyawan_tersedia(self, id_karyawan: str) -> bool:
        if self.karyawan_repository is None:
            return True

        for karyawan in self.karyawan_repository.ambil_semua_karyawan():
            if karyawan.get("id_karyawan") == id_karyawan:
                return True

        return False

    def tambah_absensi(self, absensi: Absensi) -> bool:
        if self.id_absensi_sudah_digunakan(absensi.id_absensi):
            return False

        if not self.karyawan_tersedia(absensi.id_karyawan):
            return False

        if self.cari_absensi_karyawan_by_tanggal(
            absensi.id_karyawan,
            absensi.tanggal
        ) is not None:
            return False

        self.absensi_repository.tambah_absensi(absensi.to_dict())
        return True

    def ubah_absensi(self, id_absensi: str, data_baru: Dict) -> bool:
        data_lama = self.cari_absensi_by_id(id_absensi)

        if data_lama is None:
            return False

        data_lama.update(data_baru)
        objek_absensi = Absensi.from_dict(data_lama)

        self.absensi_repository.ubah_absensi(
            id_absensi,
            objek_absensi.to_dict()
        )
        return True

    def hapus_absensi(self, id_absensi: str) -> bool:
        if self.cari_absensi_by_id(id_absensi) is None:
            return False

        self.absensi_repository.hapus_absensi(id_absensi)
        return True

    def rekap_absensi_karyawan(self, id_karyawan: str) -> Dict[str, int]:
        data_absensi = self.cari_absensi_by_karyawan(id_karyawan)

        rekap = {
            Absensi.STATUS_HADIR: 0,
            Absensi.STATUS_IZIN: 0,
            Absensi.STATUS_SAKIT: 0,
            Absensi.STATUS_ALPHA: 0
        }

        for absensi in data_absensi:
            status = absensi.get("status")

            if status in rekap:
                rekap[status] += 1

        return rekap

    def rekap_absensi_tanggal(self, tanggal: str) -> Dict[str, int]:
        data_absensi = self.cari_absensi_by_tanggal(tanggal)

        rekap = {
            Absensi.STATUS_HADIR: 0,
            Absensi.STATUS_IZIN: 0,
            Absensi.STATUS_SAKIT: 0,
            Absensi.STATUS_ALPHA: 0
        }

        for absensi in data_absensi:
            status = absensi.get("status")

            if status in rekap:
                rekap[status] += 1

        return rekap

    def hitung_total_hadir(self, id_karyawan: str) -> int:
        return self.rekap_absensi_karyawan(id_karyawan).get(
            Absensi.STATUS_HADIR,
            0
        )

    def hitung_total_izin(self, id_karyawan: str) -> int:
        return self.rekap_absensi_karyawan(id_karyawan).get(
            Absensi.STATUS_IZIN,
            0
        )

    def hitung_total_sakit(self, id_karyawan: str) -> int:
        return self.rekap_absensi_karyawan(id_karyawan).get(
            Absensi.STATUS_SAKIT,
            0
        )

    def hitung_total_alpha(self, id_karyawan: str) -> int:
        return self.rekap_absensi_karyawan(id_karyawan).get(
            Absensi.STATUS_ALPHA,
            0
        )

    def hitung_potongan_alpha(
        self,
        id_karyawan: str,
        potongan_per_alpha: float
    ) -> float:
        total_alpha = self.hitung_total_alpha(id_karyawan)
        return total_alpha * potongan_per_alpha

    def ringkasan_semua_absensi(self) -> List[str]:
        return [
            Absensi.from_dict(data).ringkasan_absensi()
            for data in self.ambil_semua_absensi()
        ]

    def ringkasan_absensi_karyawan(self, id_karyawan: str) -> List[str]:
        return [
            Absensi.from_dict(data).ringkasan_absensi()
            for data in self.cari_absensi_by_karyawan(id_karyawan)
        ]