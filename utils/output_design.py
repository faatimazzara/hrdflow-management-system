class OutputDesign:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"

    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_CYAN = "\033[46m"

    LEBAR = 80

    @classmethod
    def garis(cls, karakter: str = "═", panjang: int | None = None) -> str:
        panjang = panjang if panjang is not None else cls.LEBAR
        return f"{cls.CYAN}{karakter * panjang}{cls.RESET}"

    @classmethod
    def garis_tipis(cls, karakter: str = "─", panjang: int | None = None) -> str:
        panjang = panjang if panjang is not None else cls.LEBAR
        return f"{cls.DIM}{karakter * panjang}{cls.RESET}"

    @classmethod
    def tengah(cls, teks: str, panjang: int | None = None) -> str:
        panjang = panjang if panjang is not None else cls.LEBAR
        return teks.center(panjang)

    @classmethod
    def header_aplikasi(cls) -> None:
        print(cls.garis("═"))
        judul = "🏢 HRDFLOW MANAGEMENT SYSTEM 🏢"
        subjudul = "Sistem Manajemen Karyawan, Absensi, Lembur, dan Payroll"
        print(f"{cls.BOLD}{cls.CYAN}{cls.tengah(judul)}{cls.RESET}")
        print(f"{cls.DIM}{cls.WHITE}{cls.tengah(subjudul)}{cls.RESET}")
        print(cls.garis("═"))

    @classmethod
    def sub_header(cls, judul: str) -> None:
        print()
        print(f"{cls.BOLD}{cls.YELLOW}{cls.tengah(judul.upper())}{cls.RESET}")
        print(cls.garis_tipis())

    @classmethod
    def menu_item(cls, nomor: int, teks: str) -> str:
        # Jika opsi adalah 0 (kembali), beri warna redup agar menonjol sebagai tombol navigasi
        if nomor == 0:
            return f"{cls.YELLOW}{nomor:>2}.{cls.RESET} {cls.DIM}{teks}{cls.RESET}"
        return f"{cls.GREEN}{nomor:>2}.{cls.RESET} {cls.WHITE}{teks}{cls.RESET}"

    @classmethod
    def sukses(cls, pesan: str) -> str:
        return f"{cls.GREEN}✅ {pesan}{cls.RESET}"

    @classmethod
    def error(cls, pesan: str) -> str:
        return f"{cls.RED}❌ {pesan}{cls.RESET}"

    @classmethod
    def warning(cls, pesan: str) -> str:
        return f"{cls.YELLOW}⚠️  {pesan}{cls.RESET}"

    @classmethod
    def info(cls, pesan: str) -> str:
        return f"{cls.CYAN}ℹ️  {pesan}{cls.RESET}"

    @classmethod
    def input_label(cls, label: str) -> str:
        return f"{cls.MAGENTA}➤ {label}: {cls.RESET}"

    @classmethod
    def label(cls, nama: str, nilai: str, lebar: int = 22) -> str:
        """Menampilkan teks label dengan padding dinamis agar titik dua (:) sejajar rata."""
        return f" {cls.BOLD}{nama:<{lebar}}{cls.RESET} : {cls.CYAN}{nilai}{cls.RESET}"

    @classmethod
    def box_pesan(cls, judul: str, isi: str) -> str:
        garis = "─" * (cls.LEBAR - 2)
        hasil = [
            f"{cls.CYAN}┌{garis}┐{cls.RESET}",
            f"{cls.CYAN}│{cls.RESET}{cls.BOLD}{judul.center(cls.LEBAR - 2)}{cls.RESET}{cls.CYAN}│{cls.RESET}",
            f"{cls.CYAN}├{garis}┤{cls.RESET}"
        ]

        for baris in isi.split("\n"):
            hasil.append(f"{cls.CYAN}│{cls.RESET} {baris:<{cls.LEBAR - 4}} {cls.CYAN}│{cls.RESET}")

        hasil.append(f"{cls.CYAN}└{garis}┘{cls.RESET}")
        return "\n".join(hasil)

    @classmethod
    def tabel(cls, headers: list, rows: list) -> str:
        if not headers:
            return ""

        jumlah_kolom = len(headers)
        lebar_kolom = []

        for index in range(jumlah_kolom):
            panjang_header = len(str(headers[index]))
            panjang_data = 0

            for row in rows:
                if index < len(row):
                    panjang_data = max(panjang_data, len(str(row[index])))

            lebar_kolom.append(max(panjang_header, panjang_data, 8))

        garis_atas = "┌" + "┬".join("─" * (lebar + 2) for lebar in lebar_kolom) + "┐"
        garis_tengah = "├" + "┼".join("─" * (lebar + 2) for lebar in lebar_kolom) + "┤"
        garis_bawah = "└" + "┴".join("─" * (lebar + 2) for lebar in lebar_kolom) + "┘"

        hasil = [f"{cls.CYAN}{garis_atas}{cls.RESET}"]

        header_row = "│"
        for index, header in enumerate(headers):
            header_row += f" {cls.BOLD}{str(header):<{lebar_kolom[index]}}{cls.RESET} │"
        hasil.append(f"{cls.CYAN}{header_row}{cls.RESET}")

        hasil.append(f"{cls.CYAN}{garis_tengah}{cls.RESET}")

        for row in rows:
            data_row = "│"
            for index in range(jumlah_kolom):
                nilai = str(row[index]) if index < len(row) else "-"
                data_row += f" {nilai:<{lebar_kolom[index]}} │"
            hasil.append(data_row)

        hasil.append(f"{cls.CYAN}{garis_bawah}{cls.RESET}")

        return "\n".join(hasil)

    @classmethod
    def tampilkan_list(cls, data: list, judul: str = "Daftar Data") -> None:
        cls.sub_header(judul)

        if not data:
            print(cls.warning("Data belum tersedia."))
            return

        for nomor, item in enumerate(data, start=1):
            print(f"{cls.GREEN}{nomor}. {cls.RESET}{item}")

    @classmethod
    def tampilkan_detail(cls, judul: str, data: dict) -> None:
        """Menampilkan detail data dengan Auto-Alignment titik dua (:) dan Auto-Format Rupiah."""
        cls.sub_header(judul)

        if not data:
            print(cls.warning("Data tidak tersedia."))
            return

        # 1. Kalkulasi panjang field terpanjang untuk Alignment Presisi
        max_lebar = 0
        for key in data.keys():
            nama_field = key.replace("_", " ").title()
            if len(nama_field) > max_lebar:
                max_lebar = len(nama_field)
        
        # Tambahkan jarak spasi (padding) agar tidak terlalu mepet dengan titik dua
        lebar_optimal = max(max_lebar, 18)

        # 2. Render baris per baris
        for key, value in data.items():
            nama_field = key.replace("_", " ").title()
            
            # Deteksi otomatis untuk memformat angka menjadi Rupiah (Rp)
            kata_kunci_keuangan = ['gaji', 'tunjangan', 'bonus', 'potongan', 'insentif', 'uang', 'tarif', 'total']
            
            if isinstance(value, (int, float)) and any(k in key.lower() for k in kata_kunci_keuangan):
                nilai_str = cls.rupiah(value)
            else:
                # Format boolean True/False menjadi Ya/Tidak
                if isinstance(value, bool):
                    nilai_str = "Aktif / Ya" if value else "Non-Aktif / Tidak"
                else:
                    nilai_str = str(value)

            print(cls.label(nama_field, nilai_str, lebar_optimal))

    @classmethod
    def rupiah(cls, nominal: int | float) -> str:
        return f"Rp{nominal:,.0f}".replace(",", ".")

    @classmethod
    def pembuka(cls) -> None:
        garis_tebal = f"{cls.CYAN}{'━' * cls.LEBAR}{cls.RESET}"
        garis_tipis = f"{cls.DIM}{'─' * cls.LEBAR}{cls.RESET}"

        # ASCII ART HRDFLOW
        ascii_art = f"""{cls.BOLD}{cls.CYAN}
          ██╗  ██╗██████╗ ██████╗ ███████╗██╗      ██████╗ ██╗    ██╗
          ██║  ██║██╔══██╗██╔══██╗██╔════╝██║     ██╔═══██╗██║    ██║
          ███████║██████╔╝██║  ██║█████╗  ██║     ██║   ██║██║ █╗ ██║
          ██╔══██║██╔══██╗██║  ██║██╔══╝  ██║     ██║   ██║██║███╗██║
          ██║  ██║██║  ██║██████╔╝██║     ███████╗╚██████╔╝╚███╔███╔╝
          ╚═╝  ╚═╝╚═╝  ╚═╝╚═════╝ ╚═╝     ╚══════╝ ╚═════╝  ╚══╝╚══╝ {cls.RESET}"""
        
        print(garis_tebal)
        print(ascii_art)
        print(f"{cls.BOLD}{cls.YELLOW}{cls.tengah('M A N A G E M E N T   S Y S T E M')}{cls.RESET}")
        print(f"{cls.DIM}{cls.WHITE}{cls.tengah('Berbasis OOP (Polymorphism) & JSON Database')}{cls.RESET}")
        print(garis_tebal)
        
        # Header Grid
        print(f"{cls.BOLD}{cls.GREEN}{cls.tengah('◆  M O D U L   &   F I T U R   U T A M A  ◆')}{cls.RESET}")
        print(garis_tipis)
        
        # GRID LAYOUT: Menggunakan spasi statis matematis tanpa emoji agar 100% lurus
        # Baris 1: Security & Personil
        print(f" {cls.BLUE}[1]{cls.RESET} {cls.BOLD}{cls.BLUE}Keamanan & Akses{cls.RESET}                  {cls.DIM}│{cls.RESET} {cls.CYAN}[2]{cls.RESET} {cls.BOLD}{cls.CYAN}Manajemen Personil{cls.RESET}")
        print(f"     {cls.WHITE}Multi-Role (Admin, Manajer){cls.RESET}       {cls.DIM}│{cls.RESET}     {cls.WHITE}Subtyping & Polymorphism{cls.RESET}")
        print(f"     {cls.WHITE}PBKDF2 Password Hashing{cls.RESET}           {cls.DIM}│{cls.RESET}     {cls.WHITE}Tetap, Kontrak, & Magang{cls.RESET}")
        print(f"                                       {cls.DIM}│{cls.RESET}")

        # Baris 2: Absensi & Lembur
        print(f" {cls.RED}[3]{cls.RESET} {cls.BOLD}{cls.RED}Kontrol Kehadiran{cls.RESET}                 {cls.DIM}│{cls.RESET} {cls.YELLOW}[4]{cls.RESET} {cls.BOLD}{cls.YELLOW}Kalkulasi Lembur{cls.RESET}")
        print(f"     {cls.WHITE}Input & Pencarian Absensi{cls.RESET}         {cls.DIM}│{cls.RESET}     {cls.WHITE}Pengajuan & Persetujuan{cls.RESET}")
        print(f"     {cls.WHITE}Rekapitulasi Kehadiran{cls.RESET}            {cls.DIM}│{cls.RESET}     {cls.WHITE}Hitung Otomatis Jam/Uang{cls.RESET}")
        print(f"                                       {cls.DIM}│{cls.RESET}")

        # Baris 3: Payroll & Laporan
        print(f" {cls.GREEN}[5]{cls.RESET} {cls.BOLD}{cls.GREEN}Payroll & Penggajian{cls.RESET}              {cls.DIM}│{cls.RESET} {cls.MAGENTA}[6]{cls.RESET} {cls.BOLD}{cls.MAGENTA}Pusat Laporan HRD{cls.RESET}")
        print(f"     {cls.WHITE}Proses Gaji Batch & Individu{cls.RESET}      {cls.DIM}│{cls.RESET}     {cls.WHITE}Statistik Karyawan & HRD{cls.RESET}")
        print(f"     {cls.WHITE}Pembuatan Slip Gaji Detail{cls.RESET}        {cls.DIM}│{cls.RESET}     {cls.WHITE}Dashboard Analitik Lengkap{cls.RESET}")
        
        # Penutup Grid & Prompt Login
        print(garis_tebal)
        print(f"{cls.BOLD}{cls.YELLOW}{cls.tengah('👉  TEKAN [ ENTER ] UNTUK MASUK KE HALAMAN LOGIN')}  {cls.RESET}")
        print(garis_tebal)
        
        input(f"\n {cls.CYAN}?:{cls.RESET} ")

    @classmethod
    def penutup(cls) -> None:
        print(cls.garis("═"))
        print(f"{cls.BOLD}{cls.GREEN}{cls.tengah('TERIMA KASIH')}{cls.RESET}")
        print(f"{cls.DIM}{cls.WHITE}{cls.tengah('Sistem Manajemen HRDFlow Berhasil Ditutup.')}{cls.RESET}")
        print(cls.garis("═"))