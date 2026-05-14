from getpass import getpass

from menus.base_menu import BaseMenu
from menus.menu_laporan import MenuLaporan


class MenuManajer(BaseMenu):
    def __init__(
        self,
        auth_service,
        laporan_service,
        karyawan_service,
        absensi_service,
        lembur_service,
        payroll_service
    ) -> None:
        super().__init__("MENU MANAJER")
        self.auth_service = auth_service
        self.laporan_service = laporan_service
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
                "Lihat Data Karyawan",
                "Lihat Laporan Absensi",
                "Lihat Laporan Lembur",
                "Lihat Laporan Payroll",
                "Lihat Statistik HRD",
                "Ubah Password",
                "Logout / Kembali ke Login"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 7)

            if pilihan == 1:
                self.lihat_data_karyawan()

            elif pilihan == 2:
                self.lihat_laporan_absensi()

            elif pilihan == 3:
                self.lihat_laporan_lembur()

            elif pilihan == 4:
                self.lihat_laporan_payroll()

            elif pilihan == 5:
                self.buka_menu_laporan()

            elif pilihan == 6:
                self.ubah_password()

            elif pilihan == 7:
                if self.konfirmasi("Yakin ingin logout dan kembali ke halaman login?"):
                    self.logout()
                    break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Manajer.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return str(nilai).strip() == "0"

    def kembali_enter(self) -> None:
        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Manajer.")
        self.jeda()

    def kembali_ke_menu_manajer(self) -> None:
        print()
        self.tampilkan_pesan_info("Kembali ke Menu Manajer.")
        self.jeda()

    def lihat_data_karyawan(self) -> None:
        self.tampilkan_header()

        data_karyawan = self.karyawan_service.ambil_semua_karyawan()

        if not data_karyawan:
            self.tampilkan_data_kosong("Belum ada data karyawan.")
            self.kembali_enter()
            return

        rows = []

        for data in data_karyawan:
            rows.append([
                data.get("id_karyawan", "-"),
                data.get("nama", "-"),
                data.get("jabatan", "-"),
                data.get("departemen", "-"),
                data.get("jenis_karyawan", "-"),
                "Aktif" if data.get("status_aktif", True) else "Nonaktif"
            ])

        self.tampilkan_tabel_sederhana(
            headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
            rows=rows,
            judul="Data Karyawan"
        )

        self.kembali_enter()

    def lihat_laporan_absensi(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Laporan Absensi Berdasarkan")
            print("0. Kembali")
            print("1. Semua Data Absensi")
            print("2. ID Karyawan")
            print("3. Tanggal")
            print()

            pilihan = self.input_pilihan(0, 3)

            if pilihan == 0:
                return

            if pilihan == 1:
                data_absensi = self.absensi_service.ambil_semua_absensi()
                judul = "Laporan Semua Absensi"

            elif pilihan == 2:
                id_karyawan = self.input_teks("Masukkan ID karyawan")

                if self.is_kembali(id_karyawan):
                    return

                data_absensi = self.absensi_service.cari_absensi_by_karyawan(id_karyawan)
                judul = f"Laporan Absensi Karyawan {id_karyawan}"

            else:
                tanggal = self.input_teks("Masukkan tanggal")

                if self.is_kembali(tanggal):
                    return

                data_absensi = self.absensi_service.cari_absensi_by_tanggal(tanggal)
                judul = f"Laporan Absensi Tanggal {tanggal}"

            if not data_absensi:
                self.tampilkan_data_kosong("Data absensi tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari laporan absensi lain?"):
                    return

                continue

            rows = []

            for data in data_absensi:
                rows.append([
                    data.get("id_absensi", "-"),
                    data.get("id_karyawan", "-"),
                    data.get("tanggal", "-"),
                    data.get("status", "-"),
                    data.get("jam_masuk", "-"),
                    data.get("jam_keluar", "-")
                ])

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Status", "Masuk", "Keluar"],
                rows=rows,
                judul=judul
            )

            self.kembali_enter()
            return

    def lihat_laporan_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Laporan Lembur Berdasarkan")
            print("0. Kembali")
            print("1. Semua Data Lembur")
            print("2. ID Karyawan")
            print("3. Tanggal")
            print("4. Status Lembur")
            print()

            pilihan = self.input_pilihan(0, 4)

            if pilihan == 0:
                return

            if pilihan == 1:
                data_lembur = self.lembur_service.ambil_semua_lembur()
                judul = "Laporan Semua Lembur"

            elif pilihan == 2:
                id_karyawan = self.input_teks("Masukkan ID karyawan")

                if self.is_kembali(id_karyawan):
                    return

                data_lembur = self.lembur_service.cari_lembur_by_karyawan(id_karyawan)
                judul = f"Laporan Lembur Karyawan {id_karyawan}"

            elif pilihan == 3:
                tanggal = self.input_teks("Masukkan tanggal")

                if self.is_kembali(tanggal):
                    return

                data_lembur = self.lembur_service.cari_lembur_by_tanggal(tanggal)
                judul = f"Laporan Lembur Tanggal {tanggal}"

            else:
                status = self.pilih_status_lembur()

                if status is None:
                    return

                data_lembur = self.lembur_service.filter_lembur_by_status(status)
                judul = f"Laporan Lembur Status {status}"

            if not data_lembur:
                self.tampilkan_data_kosong("Data lembur tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari laporan lembur lain?"):
                    return

                continue

            rows = []

            for data in data_lembur:
                rows.append([
                    data.get("id_lembur", "-"),
                    data.get("id_karyawan", "-"),
                    data.get("tanggal", "-"),
                    str(data.get("jumlah_jam", 0)),
                    data.get("status", "-"),
                    f"{data.get('uang_lembur', 0):,.0f}"
                ])

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Jam", "Status", "Uang"],
                rows=rows,
                judul=judul
            )

            self.kembali_enter()
            return

    def lihat_laporan_payroll(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Laporan Payroll Berdasarkan")
            print("0. Kembali")
            print("1. Semua Data Payroll")
            print("2. ID Karyawan")
            print("3. Periode")
            print("4. Status Payroll")
            print()

            pilihan = self.input_pilihan(0, 4)

            if pilihan == 0:
                return

            if pilihan == 1:
                data_payroll = self.payroll_service.ambil_semua_payroll()
                judul = "Laporan Semua Payroll"

            elif pilihan == 2:
                id_karyawan = self.input_teks("Masukkan ID karyawan")

                if self.is_kembali(id_karyawan):
                    return

                data_payroll = self.payroll_service.cari_payroll_by_karyawan(id_karyawan)
                judul = f"Laporan Payroll Karyawan {id_karyawan}"

            elif pilihan == 3:
                bulan = self.input_teks("Masukkan bulan payroll")

                if self.is_kembali(bulan):
                    return

                tahun_input = self.input_teks("Masukkan tahun payroll")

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

                data_payroll = self.payroll_service.cari_payroll_by_periode(bulan, tahun)
                judul = f"Laporan Payroll Periode {bulan} {tahun}"

            else:
                status = self.pilih_status_payroll()

                if status is None:
                    return

                data_payroll = self.payroll_service.filter_payroll_by_status(status)
                judul = f"Laporan Payroll Status {status}"

            if not data_payroll:
                self.tampilkan_data_kosong("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari laporan payroll lain?"):
                    return

                continue

            rows = []

            for data in data_payroll:
                rows.append([
                    data.get("id_payroll", "-"),
                    data.get("id_karyawan", "-"),
                    data.get("nama_karyawan", "-"),
                    f"{data.get('bulan', '-')} {data.get('tahun', '-')}",
                    f"{data.get('total_gaji', 0):,.0f}",
                    data.get("status", "-")
                ])

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Nama", "Periode", "Total Gaji", "Status"],
                rows=rows,
                judul=judul
            )

            self.kembali_enter()
            return

    def buka_menu_laporan(self) -> None:
        menu = MenuLaporan(
            laporan_service=self.laporan_service
        )
        menu.jalankan_admin_manajer()
        self.kembali_ke_menu_manajer()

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
            self.kembali_ke_menu_manajer()
            return

        password_baru = getpass("➤ Password baru: ")

        if self.is_kembali(password_baru):
            self.kembali_ke_menu_manajer()
            return

        konfirmasi_password = getpass("➤ Konfirmasi password baru: ")

        if self.is_kembali(konfirmasi_password):
            self.kembali_ke_menu_manajer()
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
        self.tampilkan_pesan_info("Anda berhasil logout dari akun Manajer.")
        self.jeda()

    def pilih_status_lembur(self):
        print()
        print("Pilih Status Lembur")
        print("0. Kembali")
        print("1. Diajukan")
        print("2. Disetujui")
        print("3. Ditolak")
        print()

        pilihan = self.input_pilihan(0, 3)

        if pilihan == 0:
            return None

        if pilihan == 1:
            return "Diajukan"

        if pilihan == 2:
            return "Disetujui"

        return "Ditolak"

    def pilih_status_payroll(self):
        print()
        print("Pilih Status Payroll")
        print("0. Kembali")
        print("1. Draft")
        print("2. Diproses")
        print("3. Dibayar")
        print("4. Dibatalkan")
        print()

        pilihan = self.input_pilihan(0, 4)

        if pilihan == 0:
            return None

        if pilihan == 1:
            return "Draft"

        if pilihan == 2:
            return "Diproses"

        if pilihan == 3:
            return "Dibayar"

        return "Dibatalkan"