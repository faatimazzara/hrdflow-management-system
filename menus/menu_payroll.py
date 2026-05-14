from models.payroll import Payroll
from menus.base_menu import BaseMenu
from utils.id_generator import IDGenerator
from utils.output_design import OutputDesign as OD


class MenuPayroll(BaseMenu):
    def __init__(self, payroll_service) -> None:
        super().__init__("MENU PAYROLL / PENGGAJIAN")
        self.payroll_service = payroll_service

    def jalankan_admin(self) -> None:
        while True:
            self.tampilkan_header()

            daftar_menu = [
                "Proses Gaji Satu Karyawan",
                "Proses Gaji Semua Karyawan",
                "Lihat Semua Data Payroll",
                "Cari Payroll Berdasarkan ID Payroll",
                "Cari Payroll Berdasarkan ID Karyawan",
                "Cari Payroll Berdasarkan Periode",
                "Cari Payroll Berdasarkan Status",
                "Lihat Slip Gaji",
                "Ubah Potongan Payroll",
                "Tandai Payroll Dibayar",
                "Batalkan Payroll",
                "Hapus Payroll",
                "Rekap Payroll",
                "Kembali ke Menu Admin HRD"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 14)

            if pilihan == 1:
                self.proses_gaji_satu_karyawan()
            elif pilihan == 2:
                self.proses_gaji_semua_karyawan()
            elif pilihan == 3:
                self.lihat_semua_payroll()
            elif pilihan == 4:
                self.cari_payroll_by_id()
            elif pilihan == 5:
                self.cari_payroll_karyawan()
            elif pilihan == 6:
                self.cari_payroll_periode()
            elif pilihan == 7:
                self.cari_payroll_status()
            elif pilihan == 8:
                self.lihat_slip_gaji()
            elif pilihan == 9:
                self.ubah_potongan_payroll()
            elif pilihan == 10:
                self.tandai_payroll_dibayar()
            elif pilihan == 11:
                self.batalkan_payroll()
            elif pilihan == 12:
                self.hapus_payroll()
            elif pilihan == 13:
                self.rekap_payroll()
            elif pilihan == 14:
                break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Payroll.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return str(nilai).strip() == "0"

    def kembali_enter(self) -> None:
        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Payroll.")
        self.jeda()

    def input_teks_kembali(self, label: str, boleh_kosong: bool = False):
        nilai = self.input_teks(label, boleh_kosong=boleh_kosong)

        if self.is_kembali(nilai):
            return None

        return nilai

    def input_angka_kembali(self, label: str, boleh_nol: bool = True):
        while True:
            nilai = input(OD.input_label(label)).strip()

            if self.is_kembali(nilai):
                return None

            if not nilai:
                print(OD.error(f"{label} tidak boleh kosong."))
                continue

            try:
                angka = float(nilai)

                if angka < 0:
                    print(OD.error(f"{label} tidak boleh bernilai negatif."))
                    continue

                if not boleh_nol and angka == 0:
                    print(OD.error(f"{label} tidak boleh bernilai nol."))
                    continue

                return angka

            except ValueError:
                print(OD.error(f"{label} harus berupa angka."))

    def input_integer_kembali(self, label: str, boleh_nol: bool = True):
        while True:
            nilai = input(OD.input_label(label)).strip()

            if self.is_kembali(nilai):
                return None

            if not nilai:
                print(OD.error(f"{label} tidak boleh kosong."))
                continue

            try:
                angka = int(nilai)

                if angka < 0:
                    print(OD.error(f"{label} tidak boleh bernilai negatif."))
                    continue

                if not boleh_nol and angka == 0:
                    print(OD.error(f"{label} tidak boleh bernilai nol."))
                    continue

                return angka

            except ValueError:
                print(OD.error(f"{label} harus berupa bilangan bulat."))

    def proses_gaji_satu_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("ID karyawan")
            if id_karyawan is None:
                return

            bulan = self.input_teks_kembali("Bulan payroll")
            if bulan is None:
                return

            tahun = self.input_integer_kembali("Tahun payroll", boleh_nol=False)
            if tahun is None:
                return

            potongan_lain = self.input_angka_kembali("Potongan lain")
            if potongan_lain is None:
                return

            tanggal_proses = self.input_teks_kembali("Tanggal proses", boleh_kosong=True)
            if tanggal_proses is None:
                return

            if not self.konfirmasi("Proses gaji karyawan ini?"):
                self.tampilkan_pesan_info("Proses payroll dibatalkan.")
                self.jeda()
                return

            payroll = self.payroll_service.proses_gaji_karyawan(
                id_payroll=IDGenerator.generate_id_payroll(),
                id_karyawan=id_karyawan,
                bulan=bulan,
                tahun=tahun,
                potongan_lain=potongan_lain,
                tanggal_proses=tanggal_proses or "-"
            )

            if payroll is None:
                self.tampilkan_pesan_error(
                    "Payroll gagal diproses. ID karyawan tidak ditemukan atau payroll periode tersebut sudah ada."
                )

                if not self.konfirmasi("Ingin mencoba lagi?"):
                    return

                continue

            self.tampilkan_pesan_sukses("Payroll berhasil diproses.")
            print()
            print(payroll.tampilkan_slip_gaji())
            self.kembali_enter()
            return

    def proses_gaji_semua_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            bulan = self.input_teks_kembali("Bulan payroll")
            if bulan is None:
                return

            tahun = self.input_integer_kembali("Tahun payroll", boleh_nol=False)
            if tahun is None:
                return

            if not self.konfirmasi("Proses gaji semua karyawan aktif?"):
                self.tampilkan_pesan_info("Proses payroll dibatalkan.")
                self.jeda()
                return

            hasil = self.payroll_service.proses_gaji_semua_karyawan(
                bulan=bulan,
                tahun=tahun,
                pembuat_id_payroll=IDGenerator.generate_id_payroll
            )

            if not hasil:
                self.tampilkan_pesan_error(
                    "Tidak ada payroll yang diproses. Kemungkinan semua karyawan sudah memiliki payroll pada periode tersebut."
                )

                if not self.konfirmasi("Ingin mencoba periode lain?"):
                    return

                continue

            rows = []

            for payroll in hasil:
                rows.append([
                    payroll.id_payroll,
                    payroll.id_karyawan,
                    payroll.nama_karyawan,
                    payroll.jenis_karyawan,
                    f"{payroll.hitung_total_gaji():,.0f}",
                    payroll.status
                ])

            self.tampilkan_tabel_sederhana(
                headers=["ID Payroll", "ID Karyawan", "Nama", "Jenis", "Total Gaji", "Status"],
                rows=rows,
                judul=f"Hasil Proses Payroll {bulan} {tahun}"
            )

            self.tampilkan_pesan_sukses(f"Berhasil memproses {len(hasil)} payroll.")
            self.kembali_enter()
            return

    def lihat_semua_payroll(self) -> None:
        self.tampilkan_header()

        data_payroll = self.payroll_service.ambil_semua_payroll()

        if not data_payroll:
            self.tampilkan_data_kosong("Belum ada data payroll.")
            self.kembali_enter()
            return

        rows = self.buat_rows_payroll(data_payroll)

        self.tampilkan_tabel_sederhana(
            headers=["ID", "ID Karyawan", "Nama", "Periode", "Total Gaji", "Status"],
            rows=rows,
            judul="Semua Data Payroll"
        )

        self.kembali_enter()

    def cari_payroll_by_id(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_payroll = self.input_teks_kembali("Masukkan ID payroll")
            if id_payroll is None:
                return

            data = self.payroll_service.cari_payroll_by_id(id_payroll)

            if data is None:
                self.tampilkan_pesan_error("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari ID payroll lain?"):
                    return

                continue

            self.tampilkan_detail_data_payroll(data)
            self.kembali_enter()
            return

    def cari_payroll_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("Masukkan ID karyawan")
            if id_karyawan is None:
                return

            data_payroll = self.payroll_service.cari_payroll_by_karyawan(id_karyawan)

            if not data_payroll:
                self.tampilkan_data_kosong("Data payroll karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari ID karyawan lain?"):
                    return

                continue

            rows = self.buat_rows_payroll(data_payroll)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Nama", "Periode", "Total Gaji", "Status"],
                rows=rows,
                judul=f"Payroll Karyawan {id_karyawan}"
            )

            self.kembali_enter()
            return

    def cari_payroll_periode(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            bulan = self.input_teks_kembali("Masukkan bulan payroll")
            if bulan is None:
                return

            tahun = self.input_integer_kembali("Masukkan tahun payroll", boleh_nol=False)
            if tahun is None:
                return

            data_payroll = self.payroll_service.cari_payroll_by_periode(bulan, tahun)

            if not data_payroll:
                self.tampilkan_data_kosong("Data payroll pada periode tersebut tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari periode lain?"):
                    return

                continue

            rows = self.buat_rows_payroll(data_payroll)
            total_gaji = self.payroll_service.hitung_total_gaji_periode(bulan, tahun)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Nama", "Periode", "Total Gaji", "Status"],
                rows=rows,
                judul=f"Payroll Periode {bulan} {tahun}"
            )

            print()
            print(f"Total Gaji Periode {bulan} {tahun} : {total_gaji:,.0f}")

            self.kembali_enter()
            return

    def cari_payroll_status(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            status = self.pilih_status_payroll()

            if status is None:
                return

            data_payroll = self.payroll_service.filter_payroll_by_status(status)

            if not data_payroll:
                self.tampilkan_data_kosong(f"Tidak ada payroll dengan status {status}.")

                if not self.konfirmasi("Ingin memilih status lain?"):
                    return

                continue

            rows = self.buat_rows_payroll(data_payroll)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Nama", "Periode", "Total Gaji", "Status"],
                rows=rows,
                judul=f"Payroll Status {status}"
            )

            self.kembali_enter()
            return

    def lihat_slip_gaji(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Lihat Slip Gaji Berdasarkan")
            print("0. Kembali")
            print("1. ID Payroll")
            print("2. ID Karyawan dan Periode")
            print()

            pilihan = self.input_pilihan(0, 2)

            if pilihan == 0:
                return

            if pilihan == 1:
                id_payroll = self.input_teks_kembali("Masukkan ID payroll")
                if id_payroll is None:
                    return

                slip = self.payroll_service.tampilkan_slip_gaji(id_payroll)

            else:
                id_karyawan = self.input_teks_kembali("Masukkan ID karyawan")
                if id_karyawan is None:
                    return

                bulan = self.input_teks_kembali("Bulan payroll")
                if bulan is None:
                    return

                tahun = self.input_integer_kembali("Tahun payroll", boleh_nol=False)
                if tahun is None:
                    return

                slip = self.payroll_service.tampilkan_slip_gaji_karyawan(
                    id_karyawan=id_karyawan,
                    bulan=bulan,
                    tahun=tahun
                )

            if slip is None:
                self.tampilkan_pesan_error("Slip gaji tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari slip gaji lain?"):
                    return

                continue

            self.tampilkan_detail(
                data=slip,
                judul="Slip Gaji"
            )

            self.kembali_enter()
            return

    def ubah_potongan_payroll(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_payroll = self.input_teks_kembali("Masukkan ID payroll")
            if id_payroll is None:
                return

            data_payroll = self.payroll_service.cari_payroll_by_id(id_payroll)

            if data_payroll is None:
                self.tampilkan_pesan_error("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_payroll(data_payroll)

            potongan_baru = self.input_angka_kembali("Potongan lain baru")
            if potongan_baru is None:
                return

            if not self.konfirmasi("Simpan perubahan potongan payroll?"):
                self.tampilkan_pesan_info("Perubahan potongan dibatalkan.")
                self.jeda()
                return

            berhasil = self.payroll_service.ubah_potongan_lain(
                id_payroll=id_payroll,
                nominal=potongan_baru
            )

            if berhasil:
                self.tampilkan_pesan_sukses("Potongan payroll berhasil diubah.")
            else:
                self.tampilkan_pesan_error("Potongan payroll gagal diubah.")

            self.jeda()
            return

    def tandai_payroll_dibayar(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_payroll = self.input_teks_kembali("Masukkan ID payroll yang sudah dibayar")
            if id_payroll is None:
                return

            data_payroll = self.payroll_service.cari_payroll_by_id(id_payroll)

            if data_payroll is None:
                self.tampilkan_pesan_error("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_payroll(data_payroll)

            if data_payroll.get("status") == Payroll.STATUS_DIBAYAR:
                self.tampilkan_pesan_warning("Payroll ini sudah berstatus dibayar.")
                self.kembali_enter()
                return

            if data_payroll.get("status") == Payroll.STATUS_DIBATALKAN:
                self.tampilkan_pesan_warning("Payroll yang sudah dibatalkan tidak bisa ditandai dibayar.")
                self.kembali_enter()
                return

            if not self.konfirmasi("Yakin ingin menandai payroll ini sebagai dibayar?"):
                self.tampilkan_pesan_info("Proses dibatalkan.")
                self.jeda()
                return

            berhasil = self.payroll_service.tandai_payroll_dibayar(id_payroll)

            if berhasil:
                self.tampilkan_pesan_sukses("Payroll berhasil ditandai sebagai dibayar.")
            else:
                self.tampilkan_pesan_error("Payroll gagal diubah.")

            self.jeda()
            return

    def batalkan_payroll(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_payroll = self.input_teks_kembali("Masukkan ID payroll yang akan dibatalkan")
            if id_payroll is None:
                return

            data_payroll = self.payroll_service.cari_payroll_by_id(id_payroll)

            if data_payroll is None:
                self.tampilkan_pesan_error("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_payroll(data_payroll)

            if data_payroll.get("status") == Payroll.STATUS_DIBATALKAN:
                self.tampilkan_pesan_warning("Payroll ini sudah dibatalkan.")
                self.kembali_enter()
                return

            if data_payroll.get("status") == Payroll.STATUS_DIBAYAR:
                self.tampilkan_pesan_warning("Payroll sudah dibayar. Pembatalan tidak disarankan.")

                if not self.konfirmasi("Tetap batalkan payroll ini?"):
                    self.tampilkan_pesan_info("Proses pembatalan dibatalkan.")
                    self.jeda()
                    return
            else:
                if not self.konfirmasi("Yakin ingin membatalkan payroll ini?"):
                    self.tampilkan_pesan_info("Proses pembatalan dibatalkan.")
                    self.jeda()
                    return

            berhasil = self.payroll_service.batalkan_payroll(id_payroll)

            if berhasil:
                self.tampilkan_pesan_sukses("Payroll berhasil dibatalkan.")
            else:
                self.tampilkan_pesan_error("Payroll gagal dibatalkan.")

            self.jeda()
            return

    def hapus_payroll(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_payroll = self.input_teks_kembali("Masukkan ID payroll yang akan dihapus")
            if id_payroll is None:
                return

            data_payroll = self.payroll_service.cari_payroll_by_id(id_payroll)

            if data_payroll is None:
                self.tampilkan_pesan_error("Data payroll tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_payroll(data_payroll)

            if not self.konfirmasi("Yakin ingin menghapus payroll ini?"):
                self.tampilkan_pesan_info("Proses hapus data dibatalkan.")
                self.jeda()
                return

            berhasil = self.payroll_service.hapus_payroll(id_payroll)

            if berhasil:
                self.tampilkan_pesan_sukses("Data payroll berhasil dihapus.")
            else:
                self.tampilkan_pesan_error("Data payroll gagal dihapus.")

            self.jeda()
            return

    def rekap_payroll(self) -> None:
        self.tampilkan_header()

        rekap = self.payroll_service.rekap_payroll_by_status()
        total_gaji = self.payroll_service.hitung_total_gaji_semua()

        rows = [
            ["Draft", str(rekap.get(Payroll.STATUS_DRAFT, 0))],
            ["Diproses", str(rekap.get(Payroll.STATUS_DIPROSES, 0))],
            ["Dibayar", str(rekap.get(Payroll.STATUS_DIBAYAR, 0))],
            ["Dibatalkan", str(rekap.get(Payroll.STATUS_DIBATALKAN, 0))]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Status", "Jumlah"],
            rows=rows,
            judul="Rekap Status Payroll"
        )

        print()
        print(f"Total Gaji Seluruh Payroll : {total_gaji:,.0f}")

        self.kembali_enter()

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
            return Payroll.STATUS_DRAFT

        if pilihan == 2:
            return Payroll.STATUS_DIPROSES

        if pilihan == 3:
            return Payroll.STATUS_DIBAYAR

        return Payroll.STATUS_DIBATALKAN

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

    def tampilkan_detail_data_payroll(self, data: dict) -> None:
        print()
        print("Detail Data Payroll")
        print(f"ID Payroll    : {data.get('id_payroll', '-')}")
        print(f"ID Karyawan   : {data.get('id_karyawan', '-')}")
        print(f"Nama Karyawan : {data.get('nama_karyawan', '-')}")
        print(f"Jenis         : {data.get('jenis_karyawan', '-')}")
        print(f"Periode       : {data.get('bulan', '-')} {data.get('tahun', '-')}")
        print(f"Gaji Karyawan : {data.get('gaji_karyawan', 0):,.0f}")
        print(f"Uang Lembur   : {data.get('uang_lembur', 0):,.0f}")
        print(f"Potongan Lain : {data.get('potongan_lain', 0):,.0f}")
        print(f"Total Gaji    : {data.get('total_gaji', 0):,.0f}")
        print(f"Status        : {data.get('status', '-')}")
        print(f"Tgl Proses    : {data.get('tanggal_proses', '-')}")
        print()