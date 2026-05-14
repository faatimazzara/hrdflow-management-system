from menus.base_menu import BaseMenu


class MenuLaporan(BaseMenu):
    def __init__(self, laporan_service) -> None:
        super().__init__("MENU LAPORAN HRD")
        self.laporan_service = laporan_service

    def jalankan_admin_manajer(self) -> None:
        while True:
            self.tampilkan_header()

            daftar_menu = [
                "Laporan Data Karyawan",
                "Laporan Karyawan Aktif",
                "Laporan Karyawan Berdasarkan Jenis",
                "Laporan Karyawan Berdasarkan Departemen",
                "Laporan Absensi",
                "Laporan Lembur",
                "Laporan Payroll",
                "Statistik Karyawan",
                "Statistik Absensi",
                "Statistik Lembur",
                "Statistik Payroll",
                "Dashboard Ringkasan HRD",
                "Kembali ke Menu Sebelumnya"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 13)

            if pilihan == 1:
                self.laporan_data_karyawan()
            elif pilihan == 2:
                self.laporan_karyawan_aktif()
            elif pilihan == 3:
                self.laporan_karyawan_by_jenis()
            elif pilihan == 4:
                self.laporan_karyawan_by_departemen()
            elif pilihan == 5:
                self.laporan_absensi()
            elif pilihan == 6:
                self.laporan_lembur()
            elif pilihan == 7:
                self.laporan_payroll()
            elif pilihan == 8:
                self.statistik_karyawan()
            elif pilihan == 9:
                self.statistik_absensi()
            elif pilihan == 10:
                self.statistik_lembur()
            elif pilihan == 11:
                self.statistik_payroll()
            elif pilihan == 12:
                self.dashboard_ringkasan_hrd()
            elif pilihan == 13:
                break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Laporan HRD.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return str(nilai).strip() == "0"

    def kembali_enter(self) -> None:
        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Laporan HRD.")
        self.jeda()

    def laporan_data_karyawan(self) -> None:
        self.tampilkan_header()

        data_karyawan = self.laporan_service.laporan_data_karyawan()

        if not data_karyawan:
            self.tampilkan_data_kosong("Belum ada data karyawan.")
            self.kembali_enter()
            return

        rows = self.buat_rows_karyawan(data_karyawan)

        self.tampilkan_tabel_sederhana(
            headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
            rows=rows,
            judul="Laporan Data Karyawan"
        )

        self.kembali_enter()

    def laporan_karyawan_aktif(self) -> None:
        self.tampilkan_header()

        data_karyawan = self.laporan_service.laporan_karyawan_aktif()

        if not data_karyawan:
            self.tampilkan_data_kosong("Belum ada data karyawan aktif.")
            self.kembali_enter()
            return

        rows = self.buat_rows_karyawan(data_karyawan)

        self.tampilkan_tabel_sederhana(
            headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
            rows=rows,
            judul="Laporan Karyawan Aktif"
        )

        self.kembali_enter()

    def laporan_karyawan_by_jenis(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Pilih Jenis Karyawan")
            print("0. Kembali")
            print("1. Tetap")
            print("2. Kontrak")
            print("3. Magang")
            print()

            pilihan = self.input_pilihan(0, 3)

            if pilihan == 0:
                return
            elif pilihan == 1:
                jenis = "Tetap"
            elif pilihan == 2:
                jenis = "Kontrak"
            else:
                jenis = "Magang"

            data_karyawan = self.laporan_service.laporan_karyawan_by_jenis(jenis)

            if not data_karyawan:
                self.tampilkan_data_kosong(f"Belum ada data karyawan jenis {jenis}.")

                if not self.konfirmasi("Ingin memilih jenis lain?"):
                    return

                continue

            rows = self.buat_rows_karyawan(data_karyawan)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
                rows=rows,
                judul=f"Laporan Karyawan {jenis}"
            )

            self.kembali_enter()
            return

    def laporan_karyawan_by_departemen(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            departemen = self.input_teks("Masukkan nama departemen")

            if self.is_kembali(departemen):
                return

            data_karyawan = self.laporan_service.laporan_karyawan_by_departemen(
                departemen
            )

            if not data_karyawan:
                self.tampilkan_data_kosong("Belum ada data karyawan pada departemen tersebut.")

                if not self.konfirmasi("Ingin mencari departemen lain?"):
                    return

                continue

            rows = self.buat_rows_karyawan(data_karyawan)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
                rows=rows,
                judul=f"Laporan Karyawan Departemen {departemen}"
            )

            self.kembali_enter()
            return

    def laporan_absensi(self) -> None:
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
                data_absensi = self.laporan_service.laporan_absensi()
                judul = "Laporan Semua Absensi"

            elif pilihan == 2:
                id_karyawan = self.input_teks("Masukkan ID karyawan")

                if self.is_kembali(id_karyawan):
                    return

                data_absensi = self.laporan_service.laporan_absensi_karyawan(
                    id_karyawan
                )
                judul = f"Laporan Absensi Karyawan {id_karyawan}"

            else:
                tanggal = self.input_teks("Masukkan tanggal")

                if self.is_kembali(tanggal):
                    return

                data_absensi = self.laporan_service.laporan_absensi_tanggal(
                    tanggal
                )
                judul = f"Laporan Absensi Tanggal {tanggal}"

            if not data_absensi:
                self.tampilkan_data_kosong("Data absensi tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari laporan absensi lain?"):
                    return

                continue

            rows = self.buat_rows_absensi(data_absensi)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Status", "Masuk", "Keluar"],
                rows=rows,
                judul=judul
            )

            self.kembali_enter()
            return

    def laporan_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Laporan Lembur Berdasarkan")
            print("0. Kembali")
            print("1. Semua Data Lembur")
            print("2. ID Karyawan")
            print()

            pilihan = self.input_pilihan(0, 2)

            if pilihan == 0:
                return

            if pilihan == 1:
                data_lembur = self.laporan_service.laporan_lembur()
                judul = "Laporan Semua Lembur"

            else:
                id_karyawan = self.input_teks("Masukkan ID karyawan")

                if self.is_kembali(id_karyawan):
                    return

                data_lembur = self.laporan_service.laporan_lembur_karyawan(
                    id_karyawan
                )
                judul = f"Laporan Lembur Karyawan {id_karyawan}"

            if not data_lembur:
                self.tampilkan_data_kosong("Data lembur tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari laporan lembur lain?"):
                    return

                continue

            rows = self.buat_rows_lembur(data_lembur)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Jam", "Status", "Uang"],
                rows=rows,
                judul=judul
            )

            self.kembali_enter()
            return

    def laporan_payroll(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Laporan Payroll Berdasarkan")
            print("0. Kembali")
            print("1. Semua Data Payroll")
            print("2. ID Karyawan")
            print("3. Periode")
            print()

            pilihan = self.input_pilihan(0, 3)

            if pilihan == 0:
                return

            if pilihan == 1:
                data_payroll = self.laporan_service.laporan_payroll()
                judul = "Laporan Semua Payroll"

            elif pilihan == 2:
                id_karyawan = self.input_teks("Masukkan ID karyawan")

                if self.is_kembali(id_karyawan):
                    return

                data_payroll = self.laporan_service.laporan_payroll_karyawan(
                    id_karyawan
                )
                judul = f"Laporan Payroll Karyawan {id_karyawan}"

            else:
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

                data_payroll = self.laporan_service.laporan_payroll_periode(
                    bulan,
                    tahun
                )
                judul = f"Laporan Payroll Periode {bulan} {tahun}"

            if not data_payroll:
                self.tampilkan_data_kosong("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari laporan payroll lain?"):
                    return

                continue

            rows = self.buat_rows_payroll(data_payroll)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Nama", "Periode", "Total Gaji", "Status"],
                rows=rows,
                judul=judul
            )

            self.kembali_enter()
            return

    def statistik_karyawan(self) -> None:
        self.tampilkan_header()

        statistik = self.laporan_service.statistik_karyawan()

        rows_umum = [
            ["Total Karyawan", str(statistik.get("total_karyawan", 0))],
            ["Karyawan Aktif", str(statistik.get("total_karyawan_aktif", 0))],
            ["Karyawan Nonaktif", str(statistik.get("total_karyawan_nonaktif", 0))],
            ["Estimasi Total Gaji", f"{statistik.get('estimasi_total_gaji', 0):,.0f}"]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Keterangan", "Jumlah"],
            rows=rows_umum,
            judul="Statistik Umum Karyawan"
        )

        jumlah_by_jenis = statistik.get("jumlah_by_jenis", {})
        rows_jenis = [
            [jenis, str(jumlah)]
            for jenis, jumlah in jumlah_by_jenis.items()
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Jenis Karyawan", "Jumlah"],
            rows=rows_jenis,
            judul="Statistik Karyawan Berdasarkan Jenis"
        )

        jumlah_by_departemen = statistik.get("jumlah_by_departemen", {})
        rows_departemen = [
            [departemen, str(jumlah)]
            for departemen, jumlah in jumlah_by_departemen.items()
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Departemen", "Jumlah"],
            rows=rows_departemen,
            judul="Statistik Karyawan Berdasarkan Departemen"
        )

        self.kembali_enter()

    def statistik_absensi(self) -> None:
        self.tampilkan_header()

        statistik = self.laporan_service.statistik_absensi()

        rows = [
            ["Total Data Absensi", str(statistik.get("total_absensi", 0))],
            ["Hadir", str(statistik.get("hadir", 0))],
            ["Izin", str(statistik.get("izin", 0))],
            ["Sakit", str(statistik.get("sakit", 0))],
            ["Alpha", str(statistik.get("alpha", 0))]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Status", "Jumlah"],
            rows=rows,
            judul="Statistik Absensi"
        )

        self.kembali_enter()

    def statistik_lembur(self) -> None:
        self.tampilkan_header()

        statistik = self.laporan_service.statistik_lembur()
        rekap_status = statistik.get("rekap_status", {})

        rows_umum = [
            ["Total Data Lembur", str(statistik.get("total_data_lembur", 0))],
            ["Total Uang Lembur", f"{statistik.get('total_uang_lembur', 0):,.0f}"]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Keterangan", "Jumlah"],
            rows=rows_umum,
            judul="Statistik Umum Lembur"
        )

        rows_status = [
            [status, str(jumlah)]
            for status, jumlah in rekap_status.items()
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Status", "Jumlah"],
            rows=rows_status,
            judul="Statistik Lembur Berdasarkan Status"
        )

        self.kembali_enter()

    def statistik_payroll(self) -> None:
        self.tampilkan_header()

        statistik = self.laporan_service.statistik_payroll()
        rekap_status = statistik.get("rekap_status", {})

        rows_umum = [
            ["Total Data Payroll", str(statistik.get("total_data_payroll", 0))],
            ["Total Gaji Semua", f"{statistik.get('total_gaji_semua', 0):,.0f}"]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Keterangan", "Jumlah"],
            rows=rows_umum,
            judul="Statistik Umum Payroll"
        )

        rows_status = [
            [status, str(jumlah)]
            for status, jumlah in rekap_status.items()
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Status", "Jumlah"],
            rows=rows_status,
            judul="Statistik Payroll Berdasarkan Status"
        )

        self.kembali_enter()

    def dashboard_ringkasan_hrd(self) -> None:
        self.tampilkan_header()

        ringkasan = self.laporan_service.buat_ringkasan_laporan()

        rows = [
            ["Total Karyawan", str(ringkasan.get("total_karyawan", 0))],
            ["Karyawan Aktif", str(ringkasan.get("total_karyawan_aktif", 0))],
            ["Total Data Absensi", str(ringkasan.get("total_absensi", 0))],
            ["Total Data Lembur", str(ringkasan.get("total_lembur", 0))],
            ["Total Data Payroll", str(ringkasan.get("total_payroll", 0))],
            ["Total Uang Lembur", f"{ringkasan.get('total_uang_lembur', 0):,.0f}"],
            ["Total Gaji Payroll", f"{ringkasan.get('total_gaji_semua', 0):,.0f}"]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Keterangan", "Nilai"],
            rows=rows,
            judul="Dashboard Ringkasan HRD"
        )

        self.kembali_enter()

    def buat_rows_karyawan(self, data_karyawan: list) -> list:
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

        return rows

    def buat_rows_absensi(self, data_absensi: list) -> list:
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

        return rows

    def buat_rows_lembur(self, data_lembur: list) -> list:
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

        return rows

    def buat_rows_payroll(self, data_payroll: list) -> list:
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

        return rows