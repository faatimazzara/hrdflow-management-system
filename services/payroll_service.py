from typing import Dict, List, Optional

from models.payroll import Payroll
from models.karyawan import Karyawan
from models.karyawan_tetap import KaryawanTetap
from models.karyawan_kontrak import KaryawanKontrak
from models.karyawan_magang import KaryawanMagang


class PayrollService:
    def __init__(
        self,
        payroll_repository,
        karyawan_repository,
        lembur_service=None
    ) -> None:
        self.payroll_repository = payroll_repository
        self.karyawan_repository = karyawan_repository
        self.lembur_service = lembur_service

    def ambil_semua_payroll(self) -> List[Dict]:
        return self.payroll_repository.ambil_semua_payroll()

    def ambil_semua_objek_payroll(self) -> List[Payroll]:
        return [
            Payroll.from_dict(data)
            for data in self.ambil_semua_payroll()
        ]

    def ambil_semua_karyawan(self) -> List[Dict]:
        return self.karyawan_repository.ambil_semua_karyawan()

    def buat_objek_karyawan(self, data: Dict) -> Karyawan:
        jenis = data.get("jenis_karyawan", "")

        if jenis == Karyawan.JENIS_TETAP:
            return KaryawanTetap.from_dict(data)

        if jenis == Karyawan.JENIS_KONTRAK:
            return KaryawanKontrak.from_dict(data)

        if jenis == Karyawan.JENIS_MAGANG:
            return KaryawanMagang.from_dict(data)

        return Karyawan.from_dict(data)

    def cari_payroll_by_id(self, id_payroll: str) -> Optional[Dict]:
        id_payroll = id_payroll.strip()

        for payroll in self.ambil_semua_payroll():
            if payroll.get("id_payroll") == id_payroll:
                return payroll

        return None

    def cari_payroll_by_karyawan(self, id_karyawan: str) -> List[Dict]:
        id_karyawan = id_karyawan.strip()

        return [
            payroll
            for payroll in self.ambil_semua_payroll()
            if payroll.get("id_karyawan") == id_karyawan
        ]

    def cari_payroll_by_periode(self, bulan: str, tahun: int) -> List[Dict]:
        bulan = bulan.strip()

        return [
            payroll
            for payroll in self.ambil_semua_payroll()
            if payroll.get("bulan") == bulan and payroll.get("tahun") == tahun
        ]

    def cari_payroll_karyawan_by_periode(
        self,
        id_karyawan: str,
        bulan: str,
        tahun: int
    ) -> Optional[Dict]:
        id_karyawan = id_karyawan.strip()
        bulan = bulan.strip()

        for payroll in self.ambil_semua_payroll():
            if (
                payroll.get("id_karyawan") == id_karyawan
                and payroll.get("bulan") == bulan
                and payroll.get("tahun") == tahun
            ):
                return payroll

        return None

    def cari_karyawan_by_id(self, id_karyawan: str) -> Optional[Dict]:
        id_karyawan = id_karyawan.strip()

        for karyawan in self.ambil_semua_karyawan():
            if karyawan.get("id_karyawan") == id_karyawan:
                return karyawan

        return None

    def id_payroll_sudah_digunakan(self, id_payroll: str) -> bool:
        return self.cari_payroll_by_id(id_payroll) is not None

    def hitung_uang_lembur_karyawan(self, id_karyawan: str) -> float:
        if self.lembur_service is None:
            return 0

        return self.lembur_service.hitung_total_uang_lembur(id_karyawan)

    def proses_gaji_karyawan(
        self,
        id_payroll: str,
        id_karyawan: str,
        bulan: str,
        tahun: int,
        potongan_lain: float = 0,
        tanggal_proses: str = "-"
    ) -> Optional[Payroll]:
        if self.id_payroll_sudah_digunakan(id_payroll):
            return None

        data_karyawan = self.cari_karyawan_by_id(id_karyawan)

        if data_karyawan is None:
            return None

        if self.cari_payroll_karyawan_by_periode(id_karyawan, bulan, tahun) is not None:
            return None

        karyawan = self.buat_objek_karyawan(data_karyawan)
        uang_lembur = self.hitung_uang_lembur_karyawan(id_karyawan)

        payroll = Payroll.from_karyawan(
            id_payroll=id_payroll,
            karyawan=karyawan,
            bulan=bulan,
            tahun=tahun,
            uang_lembur=uang_lembur,
            potongan_lain=potongan_lain,
            status=Payroll.STATUS_DIPROSES,
            tanggal_proses=tanggal_proses
        )

        self.payroll_repository.tambah_payroll(payroll.to_dict())
        return payroll

    def proses_gaji_semua_karyawan(
        self,
        bulan: str,
        tahun: int,
        pembuat_id_payroll
    ) -> List[Payroll]:
        hasil = []

        for data_karyawan in self.ambil_semua_karyawan():
            if not data_karyawan.get("status_aktif", True):
                continue

            id_karyawan = data_karyawan.get("id_karyawan", "")

            if self.cari_payroll_karyawan_by_periode(id_karyawan, bulan, tahun) is not None:
                continue

            karyawan = self.buat_objek_karyawan(data_karyawan)
            id_payroll = pembuat_id_payroll()
            uang_lembur = self.hitung_uang_lembur_karyawan(id_karyawan)

            payroll = Payroll.from_karyawan(
                id_payroll=id_payroll,
                karyawan=karyawan,
                bulan=bulan,
                tahun=tahun,
                uang_lembur=uang_lembur,
                potongan_lain=0,
                status=Payroll.STATUS_DIPROSES
            )

            self.payroll_repository.tambah_payroll(payroll.to_dict())
            hasil.append(payroll)

        return hasil

    def ubah_payroll(self, id_payroll: str, data_baru: Dict) -> bool:
        data_lama = self.cari_payroll_by_id(id_payroll)

        if data_lama is None:
            return False

        data_lama.update(data_baru)
        objek_payroll = Payroll.from_dict(data_lama)

        self.payroll_repository.ubah_payroll(
            id_payroll,
            objek_payroll.to_dict()
        )
        return True

    def hapus_payroll(self, id_payroll: str) -> bool:
        if self.cari_payroll_by_id(id_payroll) is None:
            return False

        self.payroll_repository.hapus_payroll(id_payroll)
        return True

    def tandai_payroll_dibayar(self, id_payroll: str) -> bool:
        data_payroll = self.cari_payroll_by_id(id_payroll)

        if data_payroll is None:
            return False

        payroll = Payroll.from_dict(data_payroll)
        payroll.tandai_dibayar()

        self.payroll_repository.ubah_payroll(
            id_payroll,
            payroll.to_dict()
        )
        return True

    def batalkan_payroll(self, id_payroll: str) -> bool:
        data_payroll = self.cari_payroll_by_id(id_payroll)

        if data_payroll is None:
            return False

        payroll = Payroll.from_dict(data_payroll)
        payroll.batalkan_payroll()

        self.payroll_repository.ubah_payroll(
            id_payroll,
            payroll.to_dict()
        )
        return True

    def ubah_potongan_lain(self, id_payroll: str, nominal: float) -> bool:
        data_payroll = self.cari_payroll_by_id(id_payroll)

        if data_payroll is None:
            return False

        payroll = Payroll.from_dict(data_payroll)
        payroll.ubah_potongan_lain(nominal)

        self.payroll_repository.ubah_payroll(
            id_payroll,
            payroll.to_dict()
        )
        return True

    def tampilkan_slip_gaji(self, id_payroll: str) -> Optional[str]:
        data_payroll = self.cari_payroll_by_id(id_payroll)

        if data_payroll is None:
            return None

        return Payroll.from_dict(data_payroll).tampilkan_slip_gaji()

    def tampilkan_slip_gaji_karyawan(
        self,
        id_karyawan: str,
        bulan: str,
        tahun: int
    ) -> Optional[str]:
        data_payroll = self.cari_payroll_karyawan_by_periode(
            id_karyawan,
            bulan,
            tahun
        )

        if data_payroll is None:
            return None

        return Payroll.from_dict(data_payroll).tampilkan_slip_gaji()

    def hitung_total_gaji_periode(self, bulan: str, tahun: int) -> float:
        total = 0

        for data in self.cari_payroll_by_periode(bulan, tahun):
            payroll = Payroll.from_dict(data)
            total += payroll.hitung_total_gaji()

        return total

    def hitung_total_gaji_semua(self) -> float:
        total = 0

        for payroll in self.ambil_semua_objek_payroll():
            total += payroll.hitung_total_gaji()

        return total

    def filter_payroll_by_status(self, status: str) -> List[Dict]:
        return [
            payroll
            for payroll in self.ambil_semua_payroll()
            if payroll.get("status") == status
        ]

    def rekap_payroll_by_status(self) -> Dict[str, int]:
        rekap = {
            Payroll.STATUS_DRAFT: 0,
            Payroll.STATUS_DIPROSES: 0,
            Payroll.STATUS_DIBAYAR: 0,
            Payroll.STATUS_DIBATALKAN: 0
        }

        for payroll in self.ambil_semua_payroll():
            status = payroll.get("status")

            if status in rekap:
                rekap[status] += 1

        return rekap

    def ringkasan_semua_payroll(self) -> List[str]:
        return [
            Payroll.from_dict(data).ringkasan_payroll()
            for data in self.ambil_semua_payroll()
        ]

    def ringkasan_payroll_karyawan(self, id_karyawan: str) -> List[str]:
        return [
            Payroll.from_dict(data).ringkasan_payroll()
            for data in self.cari_payroll_by_karyawan(id_karyawan)
        ]