from datetime import datetime
from uuid import uuid4


class IDGenerator:
    @staticmethod
    def _generate(prefix: str) -> str:
        waktu = datetime.now().strftime("%y%m%d%H%M%S")
        kode_unik = uuid4().hex[:4].upper()
        return f"{prefix}{waktu}{kode_unik}"

    @staticmethod
    def generate_id_pengguna() -> str:
        return IDGenerator._generate("USR")

    @staticmethod
    def generate_id_karyawan() -> str:
        return IDGenerator._generate("KRY")

    @staticmethod
    def generate_id_absensi() -> str:
        return IDGenerator._generate("ABS")

    @staticmethod
    def generate_id_lembur() -> str:
        return IDGenerator._generate("LBR")

    @staticmethod
    def generate_id_payroll() -> str:
        return IDGenerator._generate("PAY")

    @staticmethod
    def generate_id_laporan() -> str:
        return IDGenerator._generate("LAP")

    @staticmethod
    def generate_username(nama: str) -> str:
        if not isinstance(nama, str) or not nama.strip():
            return "user" + uuid4().hex[:4].lower()

        nama_bersih = nama.strip().lower()
        nama_bersih = nama_bersih.replace(" ", ".")
        kode_unik = uuid4().hex[:3].lower()

        return f"{nama_bersih}.{kode_unik}"

    @staticmethod
    def generate_password_default(nama: str) -> str:
        if not isinstance(nama, str) or not nama.strip():
            return "password123"

        nama_depan = nama.strip().split()[0].lower()
        kode_unik = uuid4().hex[:4]

        return f"{nama_depan}{kode_unik}"

    @staticmethod
    def generate_id_custom(prefix: str) -> str:
        if not isinstance(prefix, str) or not prefix.strip():
            prefix = "ID"

        prefix = prefix.strip().upper()
        return IDGenerator._generate(prefix)

    @staticmethod
    def generate_nomor_urut(prefix: str, nomor: int, panjang_digit: int = 3) -> str:
        if not isinstance(prefix, str) or not prefix.strip():
            prefix = "ID"

        if not isinstance(nomor, int):
            raise TypeError("Nomor urut harus berupa bilangan bulat.")

        if nomor < 0:
            raise ValueError("Nomor urut tidak boleh negatif.")

        return f"{prefix.strip().upper()}{nomor:0{panjang_digit}d}"