class FormatData:
    @staticmethod
    def format_rupiah(nominal: int | float) -> str:
        try:
            return f"Rp{float(nominal):,.0f}".replace(",", ".")
        except (ValueError, TypeError):
            return "Rp0"

    @staticmethod
    def format_angka(nominal: int | float) -> str:
        try:
            return f"{float(nominal):,.0f}".replace(",", ".")
        except (ValueError, TypeError):
            return "0"

    @staticmethod
    def format_persen(nilai: int | float) -> str:
        try:
            return f"{float(nilai):.2f}%"
        except (ValueError, TypeError):
            return "0.00%"

    @staticmethod
    def format_status_aktif(status: bool) -> str:
        return "Aktif" if status else "Nonaktif"

    @staticmethod
    def format_status_absensi(status: str) -> str:
        status = status.strip().lower()

        if status == "hadir":
            return "Hadir"

        if status == "izin":
            return "Izin"

        if status == "sakit":
            return "Sakit"

        if status == "alpha":
            return "Alpha"

        return "-"

    @staticmethod
    def format_status_lembur(status: str) -> str:
        status = status.strip().lower()

        if status == "diajukan":
            return "Diajukan"

        if status == "disetujui":
            return "Disetujui"

        if status == "ditolak":
            return "Ditolak"

        return "-"

    @staticmethod
    def format_status_payroll(status: str) -> str:
        status = status.strip().lower()

        if status == "draft":
            return "Draft"

        if status == "diproses":
            return "Diproses"

        if status == "dibayar":
            return "Dibayar"

        if status == "dibatalkan":
            return "Dibatalkan"

        return "-"

    @staticmethod
    def format_nama(nama: str) -> str:
        if not isinstance(nama, str) or not nama.strip():
            return "-"

        return nama.strip().title()

    @staticmethod
    def format_teks(teks: str) -> str:
        if not isinstance(teks, str) or not teks.strip():
            return "-"

        return teks.strip()

    @staticmethod
    def format_tanggal(tanggal: str) -> str:
        if not isinstance(tanggal, str) or not tanggal.strip():
            return "-"

        return tanggal.strip()

    @staticmethod
    def format_jam(jam: str) -> str:
        if not isinstance(jam, str) or not jam.strip():
            return "-"

        return jam.strip()

    @staticmethod
    def format_bulan(bulan: str) -> str:
        if not isinstance(bulan, str) or not bulan.strip():
            return "-"

        return bulan.strip().title()

    @staticmethod
    def format_periode(bulan: str, tahun: int) -> str:
        bulan = FormatData.format_bulan(bulan)

        try:
            tahun = int(tahun)
        except (ValueError, TypeError):
            tahun = 0

        return f"{bulan} {tahun}"

    @staticmethod
    def format_id(nilai: str) -> str:
        if not isinstance(nilai, str) or not nilai.strip():
            return "-"

        return nilai.strip().upper()

    @staticmethod
    def format_boolean(nilai: bool) -> str:
        return "Ya" if nilai else "Tidak"

    @staticmethod
    def potong_teks(teks: str, panjang: int = 30) -> str:
        if not isinstance(teks, str):
            return "-"

        teks = teks.strip()

        if len(teks) <= panjang:
            return teks

        return teks[:panjang - 3] + "..."

    @staticmethod
    def data_aman(data: dict, key: str, default: str = "-") -> str:
        if not isinstance(data, dict):
            return default

        nilai = data.get(key, default)

        if nilai is None or nilai == "":
            return default

        return str(nilai)