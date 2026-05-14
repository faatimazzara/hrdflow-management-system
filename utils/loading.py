import time
import sys
from utils.output_design import OutputDesign

class Loading:
    @staticmethod
    def loading_singkat(teks: str = "Memproses") -> None:
        print()
        for titik in range(1, 4):
            sys.stdout.write(f"\r{OutputDesign.CYAN}{teks}{'.' * titik}{OutputDesign.RESET}")
            sys.stdout.flush()
            time.sleep(0.35)

        sys.stdout.write("\r" + " " * (len(teks) + 5) + "\r")
        sys.stdout.flush()

    @staticmethod
    def loading_bar(teks: str = "Loading", total: int = 25, delay: float = 0.04) -> None:
        print()
        print(f"{OutputDesign.BOLD}{OutputDesign.WHITE}{teks}{OutputDesign.RESET}")

        for i in range(total + 1):
            persen = int((i / total) * 100)
            
            # Membuat bar berwarna: Hijau untuk yang terisi, Abu-abu redup (DIM) untuk yang kosong
            bar_terisi = f"{OutputDesign.GREEN}{'█' * i}{OutputDesign.RESET}"
            bar_kosong = f"{OutputDesign.DIM}{'▒' * (total - i)}{OutputDesign.RESET}"
            
            # Menampilkan loading bar beserta persentase berwarna kuning
            sys.stdout.write(f"\r[{bar_terisi}{bar_kosong}] {OutputDesign.YELLOW}{persen}%{OutputDesign.RESET}")
            sys.stdout.flush()
            time.sleep(delay)

        print("\n")

    @staticmethod
    def loading_login() -> None:
        Loading.loading_bar("🔐 Memeriksa akun pengguna", total=25, delay=0.03)

    @staticmethod
    def loading_simpan() -> None:
        Loading.loading_bar("💾 Menyimpan data", total=25, delay=0.03)

    @staticmethod
    def loading_hapus() -> None:
        Loading.loading_bar("🗑️ Menghapus data", total=25, delay=0.03)

    @staticmethod
    def loading_proses_gaji() -> None:
        Loading.loading_bar("💰 Memproses payroll", total=30, delay=0.03)

    @staticmethod
    def loading_laporan() -> None:
        Loading.loading_bar("📊 Menyiapkan laporan", total=25, delay=0.03)

    @staticmethod
    def jeda(detik: float = 1.0) -> None:
        time.sleep(detik)

    @staticmethod
    def animasi_teks(teks: str, delay: float = 0.03) -> None:
        for karakter in teks:
            print(f"{OutputDesign.CYAN}{karakter}{OutputDesign.RESET}", end="", flush=True)
            time.sleep(delay)
        print()