from models.pengguna import Pengguna
from menus.menu_admin_hrd import MenuAdminHRD
from menus.menu_manajer import MenuManajer
from menus.menu_karyawan import MenuKaryawan


class MenuRouter:
    def __init__(
        self,
        auth_service,
        karyawan_service,
        absensi_service,
        lembur_service,
        payroll_service,
        laporan_service
    ) -> None:
        self.auth_service = auth_service
        self.karyawan_service = karyawan_service
        self.absensi_service = absensi_service
        self.lembur_service = lembur_service
        self.payroll_service = payroll_service
        self.laporan_service = laporan_service

    def arahkan_pengguna(self, pengguna) -> None:
        role = pengguna.get_role()

        if role == Pengguna.ROLE_ADMIN_HRD:
            menu = MenuAdminHRD(
                auth_service=self.auth_service,
                karyawan_service=self.karyawan_service,
                absensi_service=self.absensi_service,
                lembur_service=self.lembur_service,
                payroll_service=self.payroll_service,
                laporan_service=self.laporan_service
            )
            menu.jalankan()
            return

        if role == Pengguna.ROLE_MANAJER:
            menu = MenuManajer(
                auth_service=self.auth_service,
                laporan_service=self.laporan_service,
                karyawan_service=self.karyawan_service,
                absensi_service=self.absensi_service,
                lembur_service=self.lembur_service,
                payroll_service=self.payroll_service
            )
            menu.jalankan()
            return

        if role == Pengguna.ROLE_KARYAWAN:
            menu = MenuKaryawan(
                auth_service=self.auth_service,
                karyawan_service=self.karyawan_service,
                absensi_service=self.absensi_service,
                lembur_service=self.lembur_service,
                payroll_service=self.payroll_service
            )
            menu.jalankan()
            return

        raise ValueError("Role pengguna tidak dikenali.")