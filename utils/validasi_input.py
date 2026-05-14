from utils.output_design import OutputDesign as OD


class ValidasiInput:
    @staticmethod
    def input_teks(label: str, boleh_kosong: bool = False) -> str:
        while True:
            nilai = input(OD.input_label(label)).strip()

            if nilai:
                return nilai

            if boleh_kosong:
                return ""

            print(OD.error(f"{label} tidak boleh kosong."))

    @staticmethod
    def input_angka(label: str, boleh_nol: bool = True) -> float:
        while True:
            nilai = input(OD.input_label(label)).strip()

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

    @staticmethod
    def input_integer(label: str, boleh_nol: bool = True) -> int:
        while True:
            nilai = input(OD.input_label(label)).strip()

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

    @staticmethod
    def input_pilihan(pesan: str, batas_min: int, batas_max: int) -> int:
        while True:
            nilai = input(OD.input_label(pesan)).strip()

            if not nilai:
                print(OD.error("Pilihan tidak boleh kosong."))
                continue

            try:
                pilihan = int(nilai)

                if batas_min <= pilihan <= batas_max:
                    return pilihan

                print(
                    OD.error(
                        f"Pilihan harus berada di antara {batas_min} sampai {batas_max}."
                    )
                )

            except ValueError:
                print(OD.error("Pilihan harus berupa angka."))

    @staticmethod
    def konfirmasi(pesan: str = "Apakah ingin melanjutkan?") -> bool:
        while True:
            nilai = input(OD.input_label(f"{pesan} (y/n)")).strip().lower()

            if nilai in ["y", "ya"]:
                return True

            if nilai in ["n", "tidak"]:
                return False

            print(OD.error("Masukkan y/ya atau n/tidak."))

    @staticmethod
    def validasi_tidak_kosong(nilai: str, nama_field: str) -> str:
        if not isinstance(nilai, str):
            raise TypeError(f"{nama_field} harus berupa teks.")

        nilai = nilai.strip()

        if not nilai:
            raise ValueError(f"{nama_field} tidak boleh kosong.")

        return nilai

    @staticmethod
    def validasi_angka(nilai, nama_field: str, boleh_nol: bool = True) -> float:
        if not isinstance(nilai, (int, float)):
            raise TypeError(f"{nama_field} harus berupa angka.")

        if nilai < 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai negatif.")

        if not boleh_nol and nilai == 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai nol.")

        return float(nilai)

    @staticmethod
    def validasi_integer(nilai, nama_field: str, boleh_nol: bool = True) -> int:
        if not isinstance(nilai, int):
            raise TypeError(f"{nama_field} harus berupa bilangan bulat.")

        if nilai < 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai negatif.")

        if not boleh_nol and nilai == 0:
            raise ValueError(f"{nama_field} tidak boleh bernilai nol.")

        return nilai

    @staticmethod
    def validasi_email(email: str) -> bool:
        email = email.strip()

        if email == "-":
            return True

        return "@" in email and "." in email

    @staticmethod
    def validasi_id(prefix: str, nilai: str) -> bool:
        nilai = nilai.strip().upper()
        return nilai.startswith(prefix.upper()) and len(nilai) > len(prefix)

    @staticmethod
    def validasi_status_aktif(status) -> bool:
        return bool(status)