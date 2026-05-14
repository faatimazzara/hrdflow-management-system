from menus.base_menu import BaseMenu
from menus.menu_kelola_karyawan import MenuKelolaKaryawan
from menus.menu_absensi import MenuAbsensi
from menus.menu_lembur import MenuLembur
from menus.menu_payroll import MenuPayroll
from menus.menu_laporan import MenuLaporan


class MenuAdminHRD(BaseMenu):
    def __init__(
        self,
        auth_service,
        karyawan_service,
        absensi_service,
        lembur_service,
        payroll_service,
        laporan_service
    ) -> None:
        super().__init__("MENU ADMIN HRD")
        self.auth_service = auth_service
        self.karyawan_service = karyawan_service
        self.absensi_service = absensi_service
        self.lembur_service = lembur_service
        self.payroll_service = payroll_service
        self.laporan_service = laporan_service

    def jalankan(self) -> None:
        while True:
            self.tampilkan_header()

            user = self.auth_service.get_user_aktif()
            if user:
                print(f"Login sebagai : {user.nama} ({user.role})")

            daftar_menu = [
                "Kelola Data Karyawan",
                "Kelola Absensi",
                "Kelola Lembur",
                "Kelola Payroll / Penggajian",
                "Lihat Laporan HRD",
                "Ubah Password",
                "Logout / Kembali ke Login"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 7)

            if pilihan == 1:
                self.buka_menu_kelola_karyawan()

            elif pilihan == 2:
                self.buka_menu_absensi()

            elif pilihan == 3:
                self.buka_menu_lembur()

            elif pilihan == 4:
                self.buka_menu_payroll()

            elif pilihan == 5:
                self.buka_menu_laporan()

            elif pilihan == 6:
                self.ubah_password()

            elif pilihan == 7:
                if self.konfirmasi("Yakin ingin logout dan kembali ke halaman login?"):
                    self.logout()
                    break

    def kembali_ke_menu_admin(self) -> None:
        print()
        self.tampilkan_pesan_info("Kembali ke Menu Admin HRD.")
        self.jeda()

    def buka_menu_kelola_karyawan(self) -> None:
        menu = MenuKelolaKaryawan(
            karyawan_service=self.karyawan_service
        )
        menu.jalankan()
        self.kembali_ke_menu_admin()

    def buka_menu_absensi(self) -> None:
        menu = MenuAbsensi(
            absensi_service=self.absensi_service
        )
        menu.jalankan_admin()
        self.kembali_ke_menu_admin()

    def buka_menu_lembur(self) -> None:
        menu = MenuLembur(
            lembur_service=self.lembur_service
        )
        menu.jalankan_admin()
        self.kembali_ke_menu_admin()

    def buka_menu_payroll(self) -> None:
        menu = MenuPayroll(
            payroll_service=self.payroll_service
        )
        menu.jalankan_admin()
        self.kembali_ke_menu_admin()

    def buka_menu_laporan(self) -> None:
        menu = MenuLaporan(
            laporan_service=self.laporan_service
        )
        menu.jalankan_admin_manajer()
        self.kembali_ke_menu_admin()

    def ubah_password(self) -> None:
        self.tampilkan_header()

        user = self.auth_service.get_user_aktif()

        if user is None:
            self.tampilkan_fitur_gagal("Tidak ada user yang sedang login.")
            return

        print("Silakan isi data berikut untuk mengubah password.")
        print("Ketik kosong lalu Enter untuk membatalkan.")
        print()

        password_lama = self.input_teks("Password lama", boleh_kosong=True)

        if not password_lama:
            self.tampilkan_pesan_info("Ubah password dibatalkan.")
            self.jeda()
            return

        password_baru = self.input_teks("Password baru", boleh_kosong=True)

        if not password_baru:
            self.tampilkan_pesan_info("Ubah password dibatalkan.")
            self.jeda()
            return

        berhasil = self.auth_service.ubah_password(
            id_pengguna=user.id_pengguna,
            password_lama=password_lama,
            password_baru=password_baru
        )

        if berhasil:
            self.tampilkan_fitur_berhasil("Password berhasil diubah.")
        else:
            self.tampilkan_fitur_gagal("Password lama salah. Password gagal diubah.")

    def logout(self) -> None:
        self.auth_service.logout()
        self.tampilkan_pesan_info("Anda berhasil logout dari akun Admin HRD.")
        self.jeda()