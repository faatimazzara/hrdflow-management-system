import os
from typing import List, Optional

from utils.output_design import OutputDesign as OD
from utils.validasi_input import ValidasiInput


class BaseMenu:
    def __init__(self, judul_menu: str) -> None:
        self.judul_menu = judul_menu

    def clear_screen(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")

    def tampilkan_header(self) -> None:
        self.clear_screen()
        OD.header_aplikasi()
        OD.sub_header(self.judul_menu)

    def tampilkan_menu(self, daftar_menu: List[str]) -> None:
        for nomor, menu in enumerate(daftar_menu, start=1):
            print(OD.menu_item(nomor, menu))

        print(OD.garis())

    def input_pilihan(self, batas_min: int, batas_max: int) -> int:
        return ValidasiInput.input_pilihan(
            pesan="Pilih menu",
            batas_min=batas_min,
            batas_max=batas_max
        )

    def tampilkan_pesan_sukses(self, pesan: str) -> None:
        print(OD.sukses(pesan))

    def tampilkan_pesan_error(self, pesan: str) -> None:
        print(OD.error(pesan))

    def tampilkan_pesan_info(self, pesan: str) -> None:
        print(OD.info(pesan))

    def tampilkan_pesan_warning(self, pesan: str) -> None:
        print(OD.warning(pesan))

    def tampilkan_data_kosong(self, pesan: str = "Data belum tersedia.") -> None:
        print(OD.warning(pesan))

    def jeda(self, pesan: str = "Tekan Enter untuk melanjutkan...") -> None:
        input(OD.input_label(pesan))

    def konfirmasi(self, pesan: str = "Apakah ingin melanjutkan?") -> bool:
        return ValidasiInput.konfirmasi(pesan)

    def input_teks(self, label: str, boleh_kosong: bool = False) -> str:
        return ValidasiInput.input_teks(label, boleh_kosong)

    def input_angka(self, label: str, boleh_nol: bool = True) -> float:
        return ValidasiInput.input_angka(label, boleh_nol)

    def input_integer(self, label: str, boleh_nol: bool = True) -> int:
        return ValidasiInput.input_integer(label, boleh_nol)

    def tampilkan_tabel_sederhana(
        self,
        headers: List[str],
        rows: List[List[str]],
        judul: Optional[str] = None
    ) -> None:
        if judul:
            OD.sub_header(judul)

        if not rows:
            self.tampilkan_data_kosong()
            return

        print(OD.tabel(headers, rows))

    def tampilkan_detail(self, data: str, judul: Optional[str] = None) -> None:
        if judul:
            OD.sub_header(judul)

        print(data)
        print(OD.garis())

    def tampilkan_akses_ditolak(self) -> None:
        self.tampilkan_pesan_error("Akses ditolak. Role pengguna tidak memiliki izin untuk fitur ini.")
        self.jeda()

    def tampilkan_fitur_berhasil(self, pesan: str = "Proses berhasil dilakukan.") -> None:
        self.tampilkan_pesan_sukses(pesan)
        self.jeda()

    def tampilkan_fitur_gagal(self, pesan: str = "Proses gagal dilakukan.") -> None:
        self.tampilkan_pesan_error(pesan)
        self.jeda()