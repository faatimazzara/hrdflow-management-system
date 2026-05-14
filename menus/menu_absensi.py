from models.absensi import Absensi
from menus.base_menu import BaseMenu
from utils.id_generator import IDGenerator


class MenuAbsensi(BaseMenu):
    def __init__(self, absensi_service) -> None:
        super().__init__("MENU ABSENSI")
        self.absensi_service = absensi_service

    def jalankan_admin(self) -> None:
        while True:
            self.tampilkan_header()

            daftar_menu = [
                "Input Absensi",
                "Lihat Semua Absensi",
                "Cari Absensi Karyawan",
                "Cari Absensi Berdasarkan Tanggal",
                "Rekap Absensi Karyawan",
                "Rekap Absensi Tanggal",
                "Ubah Absensi",
                "Hapus Absensi",
                "Kembali ke Menu Admin HRD"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 9)

            if pilihan == 1:
                self.input_absensi()
            elif pilihan == 2:
                self.lihat_semua_absensi()
            elif pilihan == 3:
                self.cari_absensi_karyawan()
            elif pilihan == 4:
                self.cari_absensi_tanggal()
            elif pilihan == 5:
                self.rekap_absensi_karyawan()
            elif pilihan == 6:
                self.rekap_absensi_tanggal()
            elif pilihan == 7:
                self.ubah_absensi()
            elif pilihan == 8:
                self.hapus_absensi()
            elif pilihan == 9:
                break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Absensi.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return nilai.strip() == "0"

    def kembali_ke_menu_absensi(self) -> None:
        print()
        self.tampilkan_pesan_info("Kembali ke Menu Absensi.")
        self.jeda()

    def input_absensi(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Pilih Status Absensi")
            print("0. Kembali")
            print("1. Hadir")
            print("2. Izin")
            print("3. Sakit")
            print("4. Alpha")
            print()

            pilihan_status = self.input_pilihan(0, 4)

            if pilihan_status == 0:
                return

            status = self.ambil_status_absensi(pilihan_status)

            try:
                id_absensi = IDGenerator.generate_id_absensi()

                id_karyawan = self.input_teks("ID karyawan")
                if self.is_kembali(id_karyawan):
                    return

                tanggal = self.input_teks("Tanggal")
                if self.is_kembali(tanggal):
                    return

                keterangan = "-"

                if status == Absensi.STATUS_HADIR:
                    jam_masuk = self.input_teks("Jam masuk")
                    if self.is_kembali(jam_masuk):
                        return

                    jam_keluar = self.input_teks("Jam keluar")
                    if self.is_kembali(jam_keluar):
                        return

                else:
                    jam_masuk = "-"
                    jam_keluar = "-"
                    keterangan = self.input_teks("Keterangan", boleh_kosong=True) or "-"

                    if self.is_kembali(keterangan):
                        return

                absensi = Absensi(
                    id_absensi=id_absensi,
                    id_karyawan=id_karyawan,
                    tanggal=tanggal,
                    status=status,
                    jam_masuk=jam_masuk,
                    jam_keluar=jam_keluar,
                    keterangan=keterangan
                )

                berhasil = self.absensi_service.tambah_absensi(absensi)

                if berhasil:
                    self.tampilkan_pesan_sukses("Data absensi berhasil ditambahkan.")
                else:
                    self.tampilkan_pesan_error(
                        "Data absensi gagal ditambahkan. ID karyawan tidak ditemukan atau absensi pada tanggal tersebut sudah ada."
                    )

                if not self.konfirmasi("Ingin input absensi lagi?"):
                    return

            except (ValueError, TypeError) as error:
                self.tampilkan_pesan_error(str(error))
                self.jeda()
                return

    def lihat_semua_absensi(self) -> None:
        self.tampilkan_header()

        data_absensi = self.absensi_service.ambil_semua_absensi()

        if not data_absensi:
            self.tampilkan_data_kosong("Belum ada data absensi.")
            self.jeda()
            return

        rows = self.buat_rows_absensi(data_absensi)

        self.tampilkan_tabel_sederhana(
            headers=["ID", "ID Karyawan", "Tanggal", "Status", "Masuk", "Keluar"],
            rows=rows,
            judul="Data Absensi"
        )

        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Absensi.")
        self.jeda()

    def cari_absensi_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks("Masukkan ID karyawan")

            if self.is_kembali(id_karyawan):
                return

            data_absensi = self.absensi_service.cari_absensi_by_karyawan(id_karyawan)

            if not data_absensi:
                self.tampilkan_data_kosong("Data absensi karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari lagi?"):
                    return

                continue

            rows = self.buat_rows_absensi(data_absensi)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Status", "Masuk", "Keluar"],
                rows=rows,
                judul=f"Absensi Karyawan {id_karyawan}"
            )

            print()
            self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Absensi.")
            self.jeda()
            return

    def cari_absensi_tanggal(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            tanggal = self.input_teks("Masukkan tanggal")

            if self.is_kembali(tanggal):
                return

            data_absensi = self.absensi_service.cari_absensi_by_tanggal(tanggal)

            if not data_absensi:
                self.tampilkan_data_kosong("Data absensi pada tanggal tersebut tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari lagi?"):
                    return

                continue

            rows = self.buat_rows_absensi(data_absensi)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Status", "Masuk", "Keluar"],
                rows=rows,
                judul=f"Absensi Tanggal {tanggal}"
            )

            print()
            self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Absensi.")
            self.jeda()
            return

    def rekap_absensi_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks("Masukkan ID karyawan")

            if self.is_kembali(id_karyawan):
                return

            rekap = self.absensi_service.rekap_absensi_karyawan(id_karyawan)

            total_data = sum(rekap.values())

            if total_data == 0:
                self.tampilkan_data_kosong("Belum ada data absensi untuk karyawan tersebut.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            rows = [
                ["Hadir", str(rekap.get(Absensi.STATUS_HADIR, 0))],
                ["Izin", str(rekap.get(Absensi.STATUS_IZIN, 0))],
                ["Sakit", str(rekap.get(Absensi.STATUS_SAKIT, 0))],
                ["Alpha", str(rekap.get(Absensi.STATUS_ALPHA, 0))]
            ]

            self.tampilkan_tabel_sederhana(
                headers=["Status", "Jumlah"],
                rows=rows,
                judul=f"Rekap Absensi Karyawan {id_karyawan}"
            )

            print()
            self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Absensi.")
            self.jeda()
            return

    def rekap_absensi_tanggal(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            tanggal = self.input_teks("Masukkan tanggal")

            if self.is_kembali(tanggal):
                return

            rekap = self.absensi_service.rekap_absensi_tanggal(tanggal)

            total_data = sum(rekap.values())

            if total_data == 0:
                self.tampilkan_data_kosong("Belum ada data absensi pada tanggal tersebut.")

                if not self.konfirmasi("Ingin mencoba tanggal lain?"):
                    return

                continue

            rows = [
                ["Hadir", str(rekap.get(Absensi.STATUS_HADIR, 0))],
                ["Izin", str(rekap.get(Absensi.STATUS_IZIN, 0))],
                ["Sakit", str(rekap.get(Absensi.STATUS_SAKIT, 0))],
                ["Alpha", str(rekap.get(Absensi.STATUS_ALPHA, 0))]
            ]

            self.tampilkan_tabel_sederhana(
                headers=["Status", "Jumlah"],
                rows=rows,
                judul=f"Rekap Absensi Tanggal {tanggal}"
            )

            print()
            self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Absensi.")
            self.jeda()
            return

    def ubah_absensi(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_absensi = self.input_teks("Masukkan ID absensi yang akan diubah")

            if self.is_kembali(id_absensi):
                return

            data_absensi = self.absensi_service.cari_absensi_by_id(id_absensi)

            if data_absensi is None:
                self.tampilkan_pesan_error("Data absensi tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            print()
            print("Data Absensi Saat Ini")
            print(f"ID Absensi  : {data_absensi.get('id_absensi', '-')}")
            print(f"ID Karyawan : {data_absensi.get('id_karyawan', '-')}")
            print(f"Tanggal     : {data_absensi.get('tanggal', '-')}")
            print(f"Status      : {data_absensi.get('status', '-')}")
            print(f"Jam Masuk   : {data_absensi.get('jam_masuk', '-')}")
            print(f"Jam Keluar  : {data_absensi.get('jam_keluar', '-')}")
            print(f"Keterangan  : {data_absensi.get('keterangan', '-')}")
            print()

            print("Pilih Status Absensi Baru")
            print("0. Kembali")
            print("1. Hadir")
            print("2. Izin")
            print("3. Sakit")
            print("4. Alpha")
            print()

            pilihan_status = self.input_pilihan(0, 4)

            if pilihan_status == 0:
                return

            status_baru = self.ambil_status_absensi(pilihan_status)

            data_baru = {
                "status": status_baru
            }

            if status_baru == Absensi.STATUS_HADIR:
                jam_masuk = self.input_teks("Jam masuk baru")
                if self.is_kembali(jam_masuk):
                    return

                jam_keluar = self.input_teks("Jam keluar baru")
                if self.is_kembali(jam_keluar):
                    return

                data_baru["jam_masuk"] = jam_masuk
                data_baru["jam_keluar"] = jam_keluar
                data_baru["keterangan"] = "-"

            else:
                keterangan = self.input_teks("Keterangan baru", boleh_kosong=True) or "-"

                if self.is_kembali(keterangan):
                    return

                data_baru["jam_masuk"] = "-"
                data_baru["jam_keluar"] = "-"
                data_baru["keterangan"] = keterangan

            berhasil = self.absensi_service.ubah_absensi(id_absensi, data_baru)

            if berhasil:
                self.tampilkan_pesan_sukses("Data absensi berhasil diubah.")
            else:
                self.tampilkan_pesan_error("Data absensi gagal diubah.")

            self.jeda()
            return

    def hapus_absensi(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_absensi = self.input_teks("Masukkan ID absensi yang akan dihapus")

            if self.is_kembali(id_absensi):
                return

            data_absensi = self.absensi_service.cari_absensi_by_id(id_absensi)

            if data_absensi is None:
                self.tampilkan_pesan_error("Data absensi tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            print()
            print("Data Absensi yang Akan Dihapus")
            print(f"ID Absensi  : {data_absensi.get('id_absensi', '-')}")
            print(f"ID Karyawan : {data_absensi.get('id_karyawan', '-')}")
            print(f"Tanggal     : {data_absensi.get('tanggal', '-')}")
            print(f"Status      : {data_absensi.get('status', '-')}")
            print()

            if not self.konfirmasi("Yakin ingin menghapus data absensi ini?"):
                self.tampilkan_pesan_info("Proses hapus data dibatalkan.")
                self.jeda()
                return

            berhasil = self.absensi_service.hapus_absensi(id_absensi)

            if berhasil:
                self.tampilkan_pesan_sukses("Data absensi berhasil dihapus.")
            else:
                self.tampilkan_pesan_error("Data absensi gagal dihapus.")

            self.jeda()
            return

    def ambil_status_absensi(self, pilihan: int) -> str:
        if pilihan == 1:
            return Absensi.STATUS_HADIR

        if pilihan == 2:
            return Absensi.STATUS_IZIN

        if pilihan == 3:
            return Absensi.STATUS_SAKIT

        return Absensi.STATUS_ALPHA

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