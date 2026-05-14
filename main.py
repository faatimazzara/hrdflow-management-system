import sys
import traceback
from pathlib import Path

from models.pengguna import Pengguna
from models.admin_hrd import AdminHRD
from models.manajer import Manajer
from models.karyawan import Karyawan
from models.karyawan_tetap import KaryawanTetap
from models.karyawan_kontrak import KaryawanKontrak
from models.karyawan_magang import KaryawanMagang
from models.absensi import Absensi
from models.lembur import Lembur
from models.payroll import Payroll
from models.laporan import Laporan

from repositories.pengguna_repository import PenggunaRepository
from repositories.karyawan_repository import KaryawanRepository
from repositories.absensi_repository import AbsensiRepository
from repositories.lembur_repository import LemburRepository
from repositories.payroll_repository import PayrollRepository

from services.auth_service import AuthService
from services.karyawan_service import KaryawanService
from services.absensi_service import AbsensiService
from services.lembur_service import LemburService
from services.payroll_service import PayrollService
from services.laporan_service import LaporanService

from menus.menu_utama import MenuUtama
from menus.menu_router import MenuRouter

from utils.output_design import OutputDesign as OD
from utils.loading import Loading
from utils.clear_screen import ClearScreen
from utils.validasi_input import ValidasiInput
from utils.format_data import FormatData
from utils.id_generator import IDGenerator
from utils.password_hasher import PasswordHasher


class AplikasiHRDPayroll:
    def __init__(self) -> None:
        self.base_path = Path(__file__).parent

        self.folder_data = self.base_path / "data"
        self.folder_docs = self.base_path / "docs"

        self.file_pengguna = self.folder_data / "pengguna.json"
        self.file_karyawan = self.folder_data / "karyawan.json"
        self.file_absensi = self.folder_data / "absensi.json"
        self.file_lembur = self.folder_data / "lembur.json"
        self.file_payroll = self.folder_data / "payroll.json"

        self.pengguna_repository = None
        self.karyawan_repository = None
        self.absensi_repository = None
        self.lembur_repository = None
        self.payroll_repository = None

        self.auth_service = None
        self.karyawan_service = None
        self.absensi_service = None
        self.lembur_service = None
        self.payroll_service = None
        self.laporan_service = None

        self.menu_router = None
        self.menu_utama = None

    def jalankan(self) -> None:
        self.persiapan_awal()
        self.setup_repository()
        self.setup_service()
        self.setup_menu()
        self.cek_kesiapan_aplikasi()
        self.tampilkan_pembuka()
        self.menu_utama.jalankan()

    def persiapan_awal(self) -> None:
        self.folder_data.mkdir(exist_ok=True)
        self.folder_docs.mkdir(exist_ok=True)

    def setup_repository(self) -> None:
        self.pengguna_repository = PenggunaRepository(
            file_path=str(self.file_pengguna)
        )

        self.karyawan_repository = KaryawanRepository(
            file_path=str(self.file_karyawan)
        )

        self.absensi_repository = AbsensiRepository(
            file_path=str(self.file_absensi)
        )

        self.lembur_repository = LemburRepository(
            file_path=str(self.file_lembur)
        )

        self.payroll_repository = PayrollRepository(
            file_path=str(self.file_payroll)
        )

    def setup_service(self) -> None:
        self.auth_service = AuthService(
            pengguna_repository=self.pengguna_repository
        )

        self.karyawan_service = KaryawanService(
            karyawan_repository=self.karyawan_repository,
            pengguna_repository=self.pengguna_repository
        )

        self.absensi_service = AbsensiService(
            absensi_repository=self.absensi_repository,
            karyawan_repository=self.karyawan_repository
        )

        self.lembur_service = LemburService(
            lembur_repository=self.lembur_repository,
            karyawan_repository=self.karyawan_repository
        )

        self.payroll_service = PayrollService(
            payroll_repository=self.payroll_repository,
            karyawan_repository=self.karyawan_repository,
            lembur_service=self.lembur_service
        )

        self.laporan_service = LaporanService(
            karyawan_service=self.karyawan_service,
            absensi_service=self.absensi_service,
            lembur_service=self.lembur_service,
            payroll_service=self.payroll_service
        )

    def setup_menu(self) -> None:
        self.menu_router = MenuRouter(
            auth_service=self.auth_service,
            karyawan_service=self.karyawan_service,
            absensi_service=self.absensi_service,
            lembur_service=self.lembur_service,
            payroll_service=self.payroll_service,
            laporan_service=self.laporan_service
        )

        self.menu_utama = MenuUtama(
            auth_service=self.auth_service,
            menu_router=self.menu_router
        )

    def tampilkan_pembuka(self) -> None:
        ClearScreen.clear()
        OD.pembuka()
        Loading.loading_bar("🚀 Menyiapkan HRD Payroll CLI", total=30, delay=0.02)

    def cek_kesiapan_aplikasi(self) -> None:
        self.cek_model_terdaftar()
        self.cek_file_data()
        self.cek_hash_password()
        self.buat_laporan_awal_sistem()

    def cek_model_terdaftar(self) -> None:
        daftar_model = [
            Pengguna,
            AdminHRD,
            Manajer,
            Karyawan,
            KaryawanTetap,
            KaryawanKontrak,
            KaryawanMagang,
            Absensi,
            Lembur,
            Payroll,
            Laporan
        ]

        if len(daftar_model) != 11:
            raise RuntimeError("Jumlah model tidak sesuai. Periksa kembali folder models/.")

    def cek_file_data(self) -> None:
        daftar_file = [
            self.file_pengguna,
            self.file_karyawan,
            self.file_absensi,
            self.file_lembur,
            self.file_payroll
        ]

        for file_path in daftar_file:
            if not file_path.exists():
                raise FileNotFoundError(f"File data tidak ditemukan: {file_path}")

    def cek_hash_password(self) -> None:
        data_pengguna = self.pengguna_repository.ambil_semua_pengguna()
        data_karyawan = self.karyawan_repository.ambil_semua_karyawan()

        password_belum_hash = []

        for pengguna in data_pengguna:
            password = pengguna.get("password", "")

            if password and not PasswordHasher.is_hash(password):
                password_belum_hash.append(
                    f"pengguna.json → {pengguna.get('username', '-')}"
                )

        for karyawan in data_karyawan:
            password = karyawan.get("password", "")

            if password and not PasswordHasher.is_hash(password):
                password_belum_hash.append(
                    f"karyawan.json → {karyawan.get('username', '-')}"
                )

        if password_belum_hash:
            print(OD.warning("Ada password yang belum menggunakan hashing."))
            for data in password_belum_hash:
                print(f"- {data}")
            print(OD.info("Perbaiki password di file JSON agar login hashing berjalan benar."))
            input(OD.input_label("Tekan Enter untuk melanjutkan"))

    def buat_laporan_awal_sistem(self) -> Laporan:
        ringkasan = self.laporan_service.buat_ringkasan_laporan()

        laporan = Laporan(
            id_laporan=IDGenerator.generate_id_laporan(),
            jenis_laporan=Laporan.JENIS_STATISTIK,
            judul="Ringkasan Awal Sistem HRD Payroll",
            tanggal_dibuat="Saat aplikasi dijalankan",
            dibuat_oleh="Sistem",
            data_laporan=[
                {
                    "total_karyawan": ringkasan.get("total_karyawan", 0),
                    "total_karyawan_aktif": ringkasan.get("total_karyawan_aktif", 0),
                    "total_absensi": ringkasan.get("total_absensi", 0),
                    "total_lembur": ringkasan.get("total_lembur", 0),
                    "total_payroll": ringkasan.get("total_payroll", 0),
                    "total_uang_lembur": ringkasan.get("total_uang_lembur", 0),
                    "total_gaji_semua": ringkasan.get("total_gaji_semua", 0)
                }
            ],
            catatan="Laporan otomatis dibuat saat aplikasi dijalankan."
        )

        return laporan

    def tampilkan_status_sistem(self) -> None:
        ClearScreen.clear()
        OD.header_aplikasi()
        OD.sub_header("STATUS SISTEM")

        data_status = [
            ["Model", "11 file model aktif termasuk laporan.py"],
            ["Repository", "5 repository data aktif"],
            ["Service", "6 service aktif"],
            ["Menu", "Menu utama dan router aktif"],
            ["Database", "JSON aktif"],
            ["Hashing", "PasswordHasher aktif"],
            ["Mode", "CLI Python"]
        ]

        print(OD.tabel(["Komponen", "Status"], data_status))
        input(OD.input_label("Tekan Enter untuk masuk ke aplikasi"))


def main() -> None:
    try:
        aplikasi = AplikasiHRDPayroll()
        aplikasi.jalankan()

    except KeyboardInterrupt:
        print()
        print(OD.warning("Program dihentikan oleh pengguna."))
        print(OD.info("Terima kasih telah menggunakan HRD Payroll CLI Management System."))

    except FileNotFoundError as error:
        print()
        print(OD.error("File penting tidak ditemukan."))
        print(OD.warning(str(error)))
        print(OD.info("Pastikan struktur folder dan file sudah sesuai."))

    except ImportError as error:
        print()
        print(OD.error("Gagal melakukan import file."))
        print(OD.warning(str(error)))
        print(OD.info("Periksa nama folder, nama file, dan penulisan import."))

    except Exception as error:
        print()
        print(OD.error("Terjadi kesalahan pada program."))
        print(OD.warning(str(error)))

        pilihan = input(
            OD.input_label("Tampilkan detail error untuk debugging? (y/n)")
        ).strip().lower()

        if pilihan in ["y", "ya"]:
            print()
            traceback.print_exc()

        sys.exit(1)


if __name__ == "__main__":
    main()