from getpass import getpass

from menus.base_menu import BaseMenu
from utils.output_design import OutputDesign as OD
from utils.loading import Loading


class MenuUtama(BaseMenu):
    def __init__(self, auth_service, menu_router) -> None:
        super().__init__("LOGIN PENGGUNA")
        self.auth_service = auth_service
        self.menu_router = menu_router

    def jalankan(self) -> None:
        while True:
            berhasil_login = self.proses_login()

            if berhasil_login:
                continue

            lanjut = self.konfirmasi("Ingin mencoba login lagi?")

            if not lanjut:
                self.keluar_aplikasi()
                break

    def proses_login(self) -> bool:
        self.tampilkan_header()

        print(OD.info("Silakan login untuk masuk ke sistem."))
        print(OD.info("Gunakan akun sesuai role: Admin HRD, Manajer, atau Karyawan."))
        print(OD.garis())

        username = self.input_teks("Username")
        password = getpass("➤ Password: ")

        Loading.loading_login()

        pengguna = self.auth_service.login(username, password)

        if pengguna is None:
            self.tampilkan_pesan_error("Login gagal. Username atau password salah.")
            self.jeda()
            return False

        if not pengguna.status_aktif:
            self.auth_service.logout()
            self.tampilkan_pesan_error("Akun tidak aktif. Silakan hubungi Admin HRD.")
            self.jeda()
            return False

        self.tampilkan_pesan_sukses(f"Login berhasil. Selamat datang, {pengguna.nama}!")
        self.jeda()

        self.menu_router.arahkan_pengguna(pengguna)

        return True

    def keluar_aplikasi(self) -> None:
        self.tampilkan_header()
        print(OD.sukses("Terima kasih telah menggunakan HRDFlow Management System."))
        print(OD.info("Program selesai."))