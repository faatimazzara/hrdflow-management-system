from models.lembur import Lembur
from menus.base_menu import BaseMenu
from utils.id_generator import IDGenerator
from utils.output_design import OutputDesign as OD


class MenuLembur(BaseMenu):
    def __init__(self, lembur_service) -> None:
        super().__init__("MENU LEMBUR")
        self.lembur_service = lembur_service

    def jalankan_admin(self) -> None:
        while True:
            self.tampilkan_header()

            daftar_menu = [
                "Input Lembur",
                "Lihat Semua Lembur",
                "Cari Lembur Karyawan",
                "Cari Lembur Berdasarkan Tanggal",
                "Filter Lembur Berdasarkan Status",
                "Setujui Lembur",
                "Tolak Lembur",
                "Ubah Data Lembur",
                "Hapus Data Lembur",
                "Rekap Lembur",
                "Kembali ke Menu Admin HRD"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 11)

            if pilihan == 1:
                self.input_lembur()
            elif pilihan == 2:
                self.lihat_semua_lembur()
            elif pilihan == 3:
                self.cari_lembur_karyawan()
            elif pilihan == 4:
                self.cari_lembur_tanggal()
            elif pilihan == 5:
                self.filter_lembur_status()
            elif pilihan == 6:
                self.setujui_lembur()
            elif pilihan == 7:
                self.tolak_lembur()
            elif pilihan == 8:
                self.ubah_data_lembur()
            elif pilihan == 9:
                self.hapus_lembur()
            elif pilihan == 10:
                self.rekap_lembur()
            elif pilihan == 11:
                break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Lembur.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return str(nilai).strip() == "0"

    def kembali_enter(self) -> None:
        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Lembur.")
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

    def input_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            try:
                id_karyawan = self.input_teks_kembali("ID karyawan")
                if id_karyawan is None:
                    return

                tanggal = self.input_teks_kembali("Tanggal lembur")
                if tanggal is None:
                    return

                jumlah_jam = self.input_angka_kembali("Jumlah jam lembur")
                if jumlah_jam is None:
                    return

                tarif_per_jam = self.input_angka_kembali("Tarif lembur per jam")
                if tarif_per_jam is None:
                    return

                alasan_lembur = self.input_teks_kembali("Alasan lembur", boleh_kosong=True)
                if alasan_lembur is None:
                    return

                lembur = Lembur(
                    id_lembur=IDGenerator.generate_id_lembur(),
                    id_karyawan=id_karyawan,
                    tanggal=tanggal,
                    jumlah_jam=jumlah_jam,
                    tarif_per_jam=tarif_per_jam,
                    status=Lembur.STATUS_DIAJUKAN,
                    alasan_lembur=alasan_lembur or "-",
                    keterangan="Menunggu persetujuan"
                )

                berhasil = self.lembur_service.tambah_lembur(lembur)

                if berhasil:
                    self.tampilkan_pesan_sukses("Data lembur berhasil diajukan.")
                else:
                    self.tampilkan_pesan_error(
                        "Data lembur gagal ditambahkan. ID karyawan tidak ditemukan atau ID lembur sudah digunakan."
                    )

                if not self.konfirmasi("Ingin input lembur lagi?"):
                    return

            except (ValueError, TypeError) as error:
                self.tampilkan_pesan_error(str(error))
                self.jeda()
                return

    def lihat_semua_lembur(self) -> None:
        self.tampilkan_header()

        data_lembur = self.lembur_service.ambil_semua_lembur()

        if not data_lembur:
            self.tampilkan_data_kosong("Belum ada data lembur.")
            self.kembali_enter()
            return

        rows = self.buat_rows_lembur(data_lembur)

        self.tampilkan_tabel_sederhana(
            headers=["ID", "ID Karyawan", "Tanggal", "Jam", "Tarif", "Status", "Uang"],
            rows=rows,
            judul="Data Lembur"
        )

        self.kembali_enter()

    def cari_lembur_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("Masukkan ID karyawan")
            if id_karyawan is None:
                return

            data_lembur = self.lembur_service.cari_lembur_by_karyawan(id_karyawan)

            if not data_lembur:
                self.tampilkan_data_kosong("Data lembur karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari ID karyawan lain?"):
                    return

                continue

            rows = self.buat_rows_lembur(data_lembur)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Jam", "Tarif", "Status", "Uang"],
                rows=rows,
                judul=f"Data Lembur Karyawan {id_karyawan}"
            )

            total_jam = self.lembur_service.hitung_total_jam_lembur(id_karyawan)
            total_uang = self.lembur_service.hitung_total_uang_lembur(id_karyawan)

            print()
            print(f"Total Jam Lembur Disetujui  : {total_jam:g} jam")
            print(f"Total Uang Lembur Disetujui : {total_uang:,.0f}")

            self.kembali_enter()
            return

    def cari_lembur_tanggal(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            tanggal = self.input_teks_kembali("Masukkan tanggal lembur")
            if tanggal is None:
                return

            data_lembur = self.lembur_service.cari_lembur_by_tanggal(tanggal)

            if not data_lembur:
                self.tampilkan_data_kosong("Data lembur pada tanggal tersebut tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari tanggal lain?"):
                    return

                continue

            rows = self.buat_rows_lembur(data_lembur)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Jam", "Tarif", "Status", "Uang"],
                rows=rows,
                judul=f"Data Lembur Tanggal {tanggal}"
            )

            self.kembali_enter()
            return

    def filter_lembur_status(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Pilih Status Lembur")
            print("0. Kembali")
            print("1. Diajukan")
            print("2. Disetujui")
            print("3. Ditolak")
            print()

            pilihan = self.input_pilihan(0, 3)

            if pilihan == 0:
                return

            status = self.ambil_status_lembur(pilihan)
            data_lembur = self.lembur_service.filter_lembur_by_status(status)

            if not data_lembur:
                self.tampilkan_data_kosong(f"Tidak ada data lembur dengan status {status}.")

                if not self.konfirmasi("Ingin memilih status lain?"):
                    return

                continue

            rows = self.buat_rows_lembur(data_lembur)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "ID Karyawan", "Tanggal", "Jam", "Tarif", "Status", "Uang"],
                rows=rows,
                judul=f"Data Lembur Status {status}"
            )

            self.kembali_enter()
            return

    def setujui_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_lembur = self.input_teks_kembali("Masukkan ID lembur yang akan disetujui")
            if id_lembur is None:
                return

            data_lembur = self.lembur_service.cari_lembur_by_id(id_lembur)

            if data_lembur is None:
                self.tampilkan_pesan_error("Data lembur tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_lembur(data_lembur)

            if data_lembur.get("status") == Lembur.STATUS_DISETUJUI:
                self.tampilkan_pesan_warning("Data lembur ini sudah disetujui.")
                self.kembali_enter()
                return

            if data_lembur.get("status") == Lembur.STATUS_DITOLAK:
                self.tampilkan_pesan_warning("Data lembur ini sudah ditolak.")
                self.kembali_enter()
                return

            if not self.konfirmasi("Yakin ingin menyetujui lembur ini?"):
                self.tampilkan_pesan_info("Proses persetujuan dibatalkan.")
                self.jeda()
                return

            keterangan = self.input_teks_kembali("Keterangan persetujuan", boleh_kosong=True)
            if keterangan is None:
                return

            berhasil = self.lembur_service.setujui_lembur(
                id_lembur,
                keterangan or "Lembur disetujui."
            )

            if berhasil:
                self.tampilkan_pesan_sukses("Data lembur berhasil disetujui.")
            else:
                self.tampilkan_pesan_error("Data lembur gagal disetujui.")

            self.jeda()
            return

    def tolak_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_lembur = self.input_teks_kembali("Masukkan ID lembur yang akan ditolak")
            if id_lembur is None:
                return

            data_lembur = self.lembur_service.cari_lembur_by_id(id_lembur)

            if data_lembur is None:
                self.tampilkan_pesan_error("Data lembur tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_lembur(data_lembur)

            if data_lembur.get("status") == Lembur.STATUS_DISETUJUI:
                self.tampilkan_pesan_warning("Data lembur ini sudah disetujui.")
                self.kembali_enter()
                return

            if data_lembur.get("status") == Lembur.STATUS_DITOLAK:
                self.tampilkan_pesan_warning("Data lembur ini sudah ditolak.")
                self.kembali_enter()
                return

            if not self.konfirmasi("Yakin ingin menolak lembur ini?"):
                self.tampilkan_pesan_info("Proses penolakan dibatalkan.")
                self.jeda()
                return

            keterangan = self.input_teks_kembali("Alasan penolakan", boleh_kosong=True)
            if keterangan is None:
                return

            berhasil = self.lembur_service.tolak_lembur(
                id_lembur,
                keterangan or "Lembur ditolak."
            )

            if berhasil:
                self.tampilkan_pesan_sukses("Data lembur berhasil ditolak.")
            else:
                self.tampilkan_pesan_error("Data lembur gagal ditolak.")

            self.jeda()
            return

    def ubah_data_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_lembur = self.input_teks_kembali("Masukkan ID lembur yang akan diubah")
            if id_lembur is None:
                return

            data_lembur = self.lembur_service.cari_lembur_by_id(id_lembur)

            if data_lembur is None:
                self.tampilkan_pesan_error("Data lembur tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_lembur(data_lembur)

            if not self.konfirmasi("Lanjut ubah data lembur ini?"):
                self.tampilkan_pesan_info("Proses ubah data dibatalkan.")
                self.jeda()
                return

            try:
                jumlah_jam = self.input_angka_kembali("Jumlah jam lembur baru")
                if jumlah_jam is None:
                    return

                tarif_per_jam = self.input_angka_kembali("Tarif lembur per jam baru")
                if tarif_per_jam is None:
                    return

                alasan_lembur = self.input_teks_kembali("Alasan lembur baru", boleh_kosong=True)
                if alasan_lembur is None:
                    return

                data_baru = {
                    "jumlah_jam": jumlah_jam,
                    "tarif_per_jam": tarif_per_jam,
                    "alasan_lembur": alasan_lembur or "-",
                    "status": data_lembur.get("status", Lembur.STATUS_DIAJUKAN),
                    "keterangan": data_lembur.get("keterangan", "-")
                }

                berhasil = self.lembur_service.ubah_lembur(id_lembur, data_baru)

                if berhasil:
                    self.tampilkan_pesan_sukses("Data lembur berhasil diubah.")
                else:
                    self.tampilkan_pesan_error("Data lembur gagal diubah.")

                self.jeda()
                return

            except (ValueError, TypeError) as error:
                self.tampilkan_pesan_error(str(error))
                self.jeda()
                return

    def hapus_lembur(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_lembur = self.input_teks_kembali("Masukkan ID lembur yang akan dihapus")
            if id_lembur is None:
                return

            data_lembur = self.lembur_service.cari_lembur_by_id(id_lembur)

            if data_lembur is None:
                self.tampilkan_pesan_error("Data lembur tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            self.tampilkan_detail_data_lembur(data_lembur)

            if not self.konfirmasi("Yakin ingin menghapus data lembur ini?"):
                self.tampilkan_pesan_info("Proses hapus data dibatalkan.")
                self.jeda()
                return

            berhasil = self.lembur_service.hapus_lembur(id_lembur)

            if berhasil:
                self.tampilkan_pesan_sukses("Data lembur berhasil dihapus.")
            else:
                self.tampilkan_pesan_error("Data lembur gagal dihapus.")

            self.jeda()
            return

    def rekap_lembur(self) -> None:
        self.tampilkan_header()

        rekap = self.lembur_service.rekap_lembur_by_status()
        total_uang = self.lembur_service.hitung_total_semua_uang_lembur()

        rows = [
            ["Diajukan", str(rekap.get(Lembur.STATUS_DIAJUKAN, 0))],
            ["Disetujui", str(rekap.get(Lembur.STATUS_DISETUJUI, 0))],
            ["Ditolak", str(rekap.get(Lembur.STATUS_DITOLAK, 0))]
        ]

        self.tampilkan_tabel_sederhana(
            headers=["Status", "Jumlah"],
            rows=rows,
            judul="Rekap Status Lembur"
        )

        print()
        print(f"Total Uang Lembur Disetujui : {total_uang:,.0f}")

        self.kembali_enter()

    def ambil_status_lembur(self, pilihan: int) -> str:
        if pilihan == 1:
            return Lembur.STATUS_DIAJUKAN

        if pilihan == 2:
            return Lembur.STATUS_DISETUJUI

        return Lembur.STATUS_DITOLAK

    def buat_rows_lembur(self, data_lembur: list) -> list:
        rows = []

        for data in data_lembur:
            rows.append([
                data.get("id_lembur", "-"),
                data.get("id_karyawan", "-"),
                data.get("tanggal", "-"),
                str(data.get("jumlah_jam", 0)),
                f"{data.get('tarif_per_jam', 0):,.0f}",
                data.get("status", "-"),
                f"{data.get('uang_lembur', 0):,.0f}"
            ])

        return rows

    def tampilkan_detail_data_lembur(self, data: dict) -> None:
        print()
        print("Detail Data Lembur")
        print(f"ID Lembur     : {data.get('id_lembur', '-')}")
        print(f"ID Karyawan   : {data.get('id_karyawan', '-')}")
        print(f"Tanggal       : {data.get('tanggal', '-')}")
        print(f"Jumlah Jam    : {data.get('jumlah_jam', 0)} jam")
        print(f"Tarif/Jam     : {data.get('tarif_per_jam', 0):,.0f}")
        print(f"Status        : {data.get('status', '-')}")
        print(f"Alasan Lembur : {data.get('alasan_lembur', '-')}")
        print(f"Keterangan    : {data.get('keterangan', '-')}")
        print(f"Uang Lembur   : {data.get('uang_lembur', 0):,.0f}")
        print()