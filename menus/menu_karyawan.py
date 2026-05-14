from getpass import getpass

from menus.base_menu import BaseMenu


class MenuKaryawan(BaseMenu):
    def __init__(
        self,
        auth_service,
        karyawan_service,
        absensi_service,
        lembur_service,
        payroll_service
    ) -> None:
        super().__init__("MENU KARYAWAN")
        self.auth_service = auth_service
        self.karyawan_service = karyawan_service
        self.absensi_service = absensi_service
        self.lembur_service = lembur_service
        self.payroll_service = payroll_service

    def jalankan(self) -> None:
        while True:
            self.tampilkan_header()

            user = self.auth_service.get_user_aktif()
            if user:
                print(f"Login sebagai : {user.nama} ({user.role})")

            daftar_menu = [
                "Lihat Data Diri",
                "Lihat Riwayat Absensi",
                "Lihat Riwayat Lembur",
                "Lihat Slip Gaji",
                "Ubah Password",
                "Logout / Kembali ke Login"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 6)

            if pilihan == 1:
                self.lihat_data_diri()

            elif pilihan == 2:
                self.lihat_riwayat_absensi()

            elif pilihan == 3:
                self.lihat_riwayat_lembur()

            elif pilihan == 4:
                self.lihat_slip_gaji()

            elif pilihan == 5:
                self.ubah_password()

            elif pilihan == 6:
                if self.konfirmasi("Yakin ingin logout dan kembali ke halaman login?"):
                    self.logout()
                    break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Karyawan.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return str(nilai).strip() == "0"

    def kembali_ke_menu_karyawan(self) -> None:
        print()
        self.tampilkan_pesan_info("Kembali ke Menu Karyawan.")
        self.jeda()

    def ambil_data_karyawan_login(self):
        user = self.auth_service.get_user_aktif()

        if user is None:
            return None

        return self.karyawan_service.cari_karyawan_by_username(user.username)

    def ambil_id_karyawan_login(self):
        data_karyawan = self.ambil_data_karyawan_login()

        if data_karyawan is None:
            return None

        return data_karyawan.get("id_karyawan")

    def lihat_data_diri(self) -> None:
        self.tampilkan_header()

        data_karyawan = self.ambil_data_karyawan_login()

        if data_karyawan is None:
            self.tampilkan_fitur_gagal("Data karyawan tidak ditemukan.")
            return

        id_karyawan = data_karyawan.get("id_karyawan", "")
        objek_karyawan = self.karyawan_service.cari_objek_karyawan_by_id(
            id_karyawan
        )

        if objek_karyawan is None:
            self.tampilkan_fitur_gagal("Data karyawan tidak dapat ditampilkan.")
            return

        self.tampilkan_detail(
            data=objek_karyawan.tampilkan_info(),
            judul="Data Diri Karyawan"
        )

        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Karyawan.")
        self.jeda()

    def lihat_riwayat_absensi(self) -> None:
        self.tampilkan_header()

        id_karyawan = self.ambil_id_karyawan_login()

        if id_karyawan is None:
            self.tampilkan_fitur_gagal("Data karyawan tidak ditemukan.")
            return

        data_absensi = self.absensi_service.cari_absensi_by_karyawan(
            id_karyawan
        )

        if not data_absensi:
            self.tampilkan_data_kosong("Belum ada riwayat absensi.")
            self.jeda()
            return

        rows = []

        for data in data_absensi:
            rows.append([
                data.get("id_absensi", "-"),
                data.get("tanggal", "-"),
                data.get("status", "-"),
                data.get("jam_masuk", "-"),
                data.get("jam_keluar", "-"),
                data.get("keterangan", "-")
            ])

        self.tampilkan_tabel_sederhana(
            headers=["ID", "Tanggal", "Status", "Masuk", "Keluar", "Keterangan"],
            rows=rows,
            judul="Riwayat Absensi"
        )

        rekap = self.absensi_service.rekap_absensi_karyawan(id_karyawan)

        print()
        print("Rekap Absensi:")
        print(f"Hadir : {rekap.get('Hadir', 0)}")
        print(f"Izin  : {rekap.get('Izin', 0)}")
        print(f"Sakit : {rekap.get('Sakit', 0)}")
        print(f"Alpha : {rekap.get('Alpha', 0)}")

        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Karyawan.")
        self.jeda()

    def lihat_riwayat_lembur(self) -> None:
        self.tampilkan_header()

        id_karyawan = self.ambil_id_karyawan_login()

        if id_karyawan is None:
            self.tampilkan_fitur_gagal("Data karyawan tidak ditemukan.")
            return

        data_lembur = self.lembur_service.cari_lembur_by_karyawan(
            id_karyawan
        )

        if not data_lembur:
            self.tampilkan_data_kosong("Belum ada riwayat lembur.")
            self.jeda()
            return

        rows = []

        for data in data_lembur:
            rows.append([
                data.get("id_lembur", "-"),
                data.get("tanggal", "-"),
                str(data.get("jumlah_jam", 0)),
                f"{data.get('tarif_per_jam', 0):,.0f}",
                data.get("status", "-"),
                f"{data.get('uang_lembur', 0):,.0f}"
            ])

        self.tampilkan_tabel_sederhana(
            headers=["ID", "Tanggal", "Jam", "Tarif/Jam", "Status", "Uang"],
            rows=rows,
            judul="Riwayat Lembur"
        )

        total_jam = self.lembur_service.hitung_total_jam_lembur(id_karyawan)
        total_uang = self.lembur_service.hitung_total_uang_lembur(id_karyawan)

        print()
        print("Rekap Lembur Disetujui:")
        print(f"Total Jam Lembur  : {total_jam:g} jam")
        print(f"Total Uang Lembur : {total_uang:,.0f}")

        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Karyawan.")
        self.jeda()

    def lihat_slip_gaji(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.ambil_id_karyawan_login()

            if id_karyawan is None:
                self.tampilkan_fitur_gagal("Data karyawan tidak ditemukan.")
                return

            bulan = self.input_teks("Bulan payroll")

            if self.is_kembali(bulan):
                return

            tahun_input = self.input_teks("Tahun payroll")

            if self.is_kembali(tahun_input):
                return

            try:
                tahun = int(tahun_input)

                if tahun <= 0:
                    self.tampilkan_pesan_error("Tahun harus lebih dari 0.")
                    self.jeda()
                    continue

            except ValueError:
                self.tampilkan_pesan_error("Tahun harus berupa angka.")
                self.jeda()
                continue

            slip = self.payroll_service.tampilkan_slip_gaji_karyawan(
                id_karyawan=id_karyawan,
                bulan=bulan,
                tahun=tahun
            )

            if slip is None:
                self.tampilkan_pesan_error("Slip gaji pada periode tersebut tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari slip gaji lain?"):
                    return

                continue

            self.tampilkan_detail(
                data=slip,
                judul="Slip Gaji Karyawan"
            )

            print()
            self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Karyawan.")
            self.jeda()
            return

    def ubah_password(self) -> None:
        self.tampilkan_header()
        self.tampilkan_petunjuk_kembali()

        user = self.auth_service.get_user_aktif()

        if user is None:
            self.tampilkan_fitur_gagal("Tidak ada user yang sedang login.")
            return

        print("Silakan isi data berikut untuk mengubah password.")
        print("Ketik 0 untuk membatalkan dan kembali.")
        print()

        password_lama = getpass("➤ Password lama: ")

        if self.is_kembali(password_lama):
            self.kembali_ke_menu_karyawan()
            return

        password_baru = getpass("➤ Password baru: ")

        if self.is_kembali(password_baru):
            self.kembali_ke_menu_karyawan()
            return

        konfirmasi_password = getpass("➤ Konfirmasi password baru: ")

        if self.is_kembali(konfirmasi_password):
            self.kembali_ke_menu_karyawan()
            return

        if password_baru != konfirmasi_password:
            self.tampilkan_fitur_gagal("Konfirmasi password tidak sama.")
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
        self.tampilkan_pesan_info("Anda berhasil logout dari akun Karyawan.")
        self.jeda()