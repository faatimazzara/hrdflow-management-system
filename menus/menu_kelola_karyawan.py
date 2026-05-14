from getpass import getpass
from typing import Optional

from models.karyawan import Karyawan
from models.karyawan_tetap import KaryawanTetap
from models.karyawan_kontrak import KaryawanKontrak
from models.karyawan_magang import KaryawanMagang

from menus.base_menu import BaseMenu
from utils.id_generator import IDGenerator
from utils.output_design import OutputDesign as OD


class MenuKelolaKaryawan(BaseMenu):
    def __init__(self, karyawan_service) -> None:
        super().__init__("MENU KELOLA DATA KARYAWAN")
        self.karyawan_service = karyawan_service

    def jalankan(self) -> None:
        while True:
            self.tampilkan_header()

            daftar_menu = [
                "Tambah Karyawan",
                "Lihat Semua Karyawan",
                "Cari Karyawan",
                "Ubah Data Karyawan",
                "Nonaktifkan Karyawan",
                "Aktifkan Karyawan",
                "Hapus Karyawan",
                "Kembali ke Menu Admin HRD"
            ]

            self.tampilkan_menu(daftar_menu)
            pilihan = self.input_pilihan(1, 8)

            if pilihan == 1:
                self.tambah_karyawan()
            elif pilihan == 2:
                self.lihat_semua_karyawan()
            elif pilihan == 3:
                self.cari_karyawan()
            elif pilihan == 4:
                self.ubah_data_karyawan()
            elif pilihan == 5:
                self.nonaktifkan_karyawan()
            elif pilihan == 6:
                self.aktifkan_karyawan()
            elif pilihan == 7:
                self.hapus_karyawan()
            elif pilihan == 8:
                break

    def tampilkan_petunjuk_kembali(self) -> None:
        print()
        print("Ketik 0 untuk kembali ke Menu Kelola Data Karyawan.")
        print()

    def is_kembali(self, nilai: str) -> bool:
        return str(nilai).strip() == "0"

    def input_teks_kembali(self, label: str, boleh_kosong: bool = False) -> Optional[str]:
        nilai = self.input_teks(label, boleh_kosong=boleh_kosong)

        if self.is_kembali(nilai):
            return None

        return nilai

    def input_password_kembali(self, label: str) -> Optional[str]:
        nilai = getpass(f"➤ {label}: ").strip()

        if self.is_kembali(nilai):
            return None

        if not nilai:
            print(OD.error(f"{label} tidak boleh kosong."))
            return self.input_password_kembali(label)

        return nilai

    def input_angka_kembali(self, label: str, boleh_nol: bool = True) -> Optional[float]:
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

    def input_integer_kembali(self, label: str, boleh_nol: bool = True) -> Optional[int]:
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

    def kembali_ke_menu(self) -> None:
        print()
        self.tampilkan_pesan_info("Kembali ke Menu Kelola Data Karyawan.")
        self.jeda()

    def tambah_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Pilih Jenis Karyawan")
            print("0. Kembali")
            print("1. Karyawan Tetap")
            print("2. Karyawan Kontrak")
            print("3. Karyawan Magang")
            print()

            pilihan = self.input_pilihan(0, 3)

            if pilihan == 0:
                return

            data_umum = self.input_data_umum_karyawan()

            if data_umum is None:
                return

            try:
                if pilihan == 1:
                    karyawan = self.input_karyawan_tetap(data_umum)
                elif pilihan == 2:
                    karyawan = self.input_karyawan_kontrak(data_umum)
                else:
                    karyawan = self.input_karyawan_magang(data_umum)

                if karyawan is None:
                    return

                berhasil = self.karyawan_service.tambah_karyawan(karyawan)

                if berhasil:
                    self.tampilkan_pesan_sukses("Data karyawan berhasil ditambahkan.")
                else:
                    self.tampilkan_pesan_error(
                        "Data gagal ditambahkan. ID karyawan atau username sudah digunakan."
                    )

                if not self.konfirmasi("Ingin menambahkan karyawan lagi?"):
                    return

            except (ValueError, TypeError) as error:
                self.tampilkan_pesan_error(str(error))
                self.jeda()
                return

    def input_data_umum_karyawan(self) -> Optional[dict]:
        nama = self.input_teks_kembali("Nama lengkap")
        if nama is None:
            return None

        username = self.input_teks_kembali("Username")
        if username is None:
            return None

        password = self.input_password_kembali("Password")
        if password is None:
            return None

        email = self.input_teks_kembali("Email", boleh_kosong=True)
        if email is None:
            return None

        no_telepon = self.input_teks_kembali("No. telepon", boleh_kosong=True)
        if no_telepon is None:
            return None

        jabatan = self.input_teks_kembali("Jabatan")
        if jabatan is None:
            return None

        departemen = self.input_teks_kembali("Departemen")
        if departemen is None:
            return None

        gaji_pokok = self.input_angka_kembali("Gaji pokok")
        if gaji_pokok is None:
            return None

        alamat = self.input_teks_kembali("Alamat", boleh_kosong=True)
        if alamat is None:
            return None

        tanggal_masuk = self.input_teks_kembali("Tanggal masuk")
        if tanggal_masuk is None:
            return None

        return {
            "id_pengguna": IDGenerator.generate_id_pengguna(),
            "id_karyawan": IDGenerator.generate_id_karyawan(),
            "nama": nama,
            "username": username,
            "password": password,
            "email": email or "-",
            "no_telepon": no_telepon or "-",
            "jabatan": jabatan,
            "departemen": departemen,
            "gaji_pokok": gaji_pokok,
            "alamat": alamat or "-",
            "tanggal_masuk": tanggal_masuk
        }

    def input_karyawan_tetap(self, data: dict) -> Optional[KaryawanTetap]:
        tunjangan_jabatan = self.input_angka_kembali("Tunjangan jabatan")
        if tunjangan_jabatan is None:
            return None

        tunjangan_transport = self.input_angka_kembali("Tunjangan transport")
        if tunjangan_transport is None:
            return None

        tunjangan_makan = self.input_angka_kembali("Tunjangan makan")
        if tunjangan_makan is None:
            return None

        bonus_kinerja = self.input_angka_kembali("Bonus kinerja")
        if bonus_kinerja is None:
            return None

        potongan_bpjs = self.input_angka_kembali("Potongan BPJS")
        if potongan_bpjs is None:
            return None

        return KaryawanTetap(
            id_pengguna=data["id_pengguna"],
            nama=data["nama"],
            username=data["username"],
            password=data["password"],
            id_karyawan=data["id_karyawan"],
            jabatan=data["jabatan"],
            departemen=data["departemen"],
            gaji_pokok=data["gaji_pokok"],
            email=data["email"],
            no_telepon=data["no_telepon"],
            alamat=data["alamat"],
            tanggal_masuk=data["tanggal_masuk"],
            tunjangan_jabatan=tunjangan_jabatan,
            tunjangan_transport=tunjangan_transport,
            tunjangan_makan=tunjangan_makan,
            bonus_kinerja=bonus_kinerja,
            potongan_bpjs=potongan_bpjs
        )

    def input_karyawan_kontrak(self, data: dict) -> Optional[KaryawanKontrak]:
        tanggal_mulai_kontrak = self.input_teks_kembali("Tanggal mulai kontrak")
        if tanggal_mulai_kontrak is None:
            return None

        tanggal_selesai_kontrak = self.input_teks_kembali("Tanggal selesai kontrak")
        if tanggal_selesai_kontrak is None:
            return None

        durasi_kontrak_bulan = self.input_integer_kembali("Durasi kontrak bulan")
        if durasi_kontrak_bulan is None:
            return None

        insentif_proyek = self.input_angka_kembali("Insentif proyek")
        if insentif_proyek is None:
            return None

        potongan_absensi = self.input_angka_kembali("Potongan absensi")
        if potongan_absensi is None:
            return None

        return KaryawanKontrak(
            id_pengguna=data["id_pengguna"],
            nama=data["nama"],
            username=data["username"],
            password=data["password"],
            id_karyawan=data["id_karyawan"],
            jabatan=data["jabatan"],
            departemen=data["departemen"],
            gaji_pokok=data["gaji_pokok"],
            email=data["email"],
            no_telepon=data["no_telepon"],
            alamat=data["alamat"],
            tanggal_masuk=data["tanggal_masuk"],
            tanggal_mulai_kontrak=tanggal_mulai_kontrak,
            tanggal_selesai_kontrak=tanggal_selesai_kontrak,
            durasi_kontrak_bulan=durasi_kontrak_bulan,
            insentif_proyek=insentif_proyek,
            potongan_absensi=potongan_absensi
        )

    def input_karyawan_magang(self, data: dict) -> Optional[KaryawanMagang]:
        asal_kampus = self.input_teks_kembali("Asal kampus")
        if asal_kampus is None:
            return None

        jurusan = self.input_teks_kembali("Jurusan")
        if jurusan is None:
            return None

        tanggal_mulai_magang = self.input_teks_kembali("Tanggal mulai magang")
        if tanggal_mulai_magang is None:
            return None

        tanggal_selesai_magang = self.input_teks_kembali("Tanggal selesai magang")
        if tanggal_selesai_magang is None:
            return None

        durasi_magang_bulan = self.input_integer_kembali("Durasi magang bulan")
        if durasi_magang_bulan is None:
            return None

        uang_saku = self.input_angka_kembali("Uang saku")
        if uang_saku is None:
            return None

        bonus_magang = self.input_angka_kembali("Bonus magang")
        if bonus_magang is None:
            return None

        potongan_absensi = self.input_angka_kembali("Potongan absensi")
        if potongan_absensi is None:
            return None

        return KaryawanMagang(
            id_pengguna=data["id_pengguna"],
            nama=data["nama"],
            username=data["username"],
            password=data["password"],
            id_karyawan=data["id_karyawan"],
            jabatan=data["jabatan"],
            departemen=data["departemen"],
            gaji_pokok=0,
            email=data["email"],
            no_telepon=data["no_telepon"],
            alamat=data["alamat"],
            tanggal_masuk=data["tanggal_masuk"],
            asal_kampus=asal_kampus,
            jurusan=jurusan,
            tanggal_mulai_magang=tanggal_mulai_magang,
            tanggal_selesai_magang=tanggal_selesai_magang,
            durasi_magang_bulan=durasi_magang_bulan,
            uang_saku=uang_saku,
            bonus_magang=bonus_magang,
            potongan_absensi=potongan_absensi
        )

    def lihat_semua_karyawan(self) -> None:
        self.tampilkan_header()

        data_karyawan = self.karyawan_service.ambil_semua_karyawan()

        if not data_karyawan:
            self.tampilkan_data_kosong("Belum ada data karyawan.")
            self.jeda()
            return

        rows = self.buat_rows_karyawan(data_karyawan)

        self.tampilkan_tabel_sederhana(
            headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
            rows=rows,
            judul="Daftar Semua Karyawan"
        )

        print()
        self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Kelola Data Karyawan.")
        self.jeda()

    def cari_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            print("Cari Berdasarkan")
            print("0. Kembali")
            print("1. ID Karyawan")
            print("2. Nama Karyawan")
            print("3. Jenis Karyawan")
            print("4. Departemen")
            print()

            pilihan = self.input_pilihan(0, 4)

            if pilihan == 0:
                return

            if pilihan == 1:
                id_karyawan = self.input_teks_kembali("Masukkan ID karyawan")
                if id_karyawan is None:
                    return

                data = self.karyawan_service.cari_karyawan_by_id(id_karyawan)
                hasil = [data] if data else []

            elif pilihan == 2:
                keyword = self.input_teks_kembali("Masukkan nama karyawan")
                if keyword is None:
                    return

                hasil = self.karyawan_service.cari_karyawan_by_nama(keyword)

            elif pilihan == 3:
                jenis = self.pilih_jenis_karyawan()
                if jenis is None:
                    return

                hasil = self.karyawan_service.filter_karyawan_by_jenis(jenis)

            else:
                departemen = self.input_teks_kembali("Masukkan departemen")
                if departemen is None:
                    return

                hasil = self.karyawan_service.filter_karyawan_by_departemen(departemen)

            if not hasil:
                self.tampilkan_data_kosong("Data karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencari lagi?"):
                    return

                continue

            rows = self.buat_rows_karyawan(hasil)

            self.tampilkan_tabel_sederhana(
                headers=["ID", "Nama", "Jabatan", "Departemen", "Jenis", "Status"],
                rows=rows,
                judul="Hasil Pencarian Karyawan"
            )

            if len(hasil) == 1:
                tampil_detail = self.konfirmasi("Tampilkan detail karyawan?")
                if tampil_detail:
                    objek = self.karyawan_service.cari_objek_karyawan_by_id(
                        hasil[0].get("id_karyawan", "")
                    )
                    if objek:
                        self.tampilkan_detail(objek.tampilkan_info(), "Detail Karyawan")

            print()
            self.tampilkan_pesan_info("Tekan Enter untuk kembali ke Menu Kelola Data Karyawan.")
            self.jeda()
            return

    def ubah_data_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("Masukkan ID karyawan yang akan diubah")
            if id_karyawan is None:
                return

            data_lama = self.karyawan_service.cari_karyawan_by_id(id_karyawan)

            if data_lama is None:
                self.tampilkan_pesan_error("Data karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            print()
            print("Data saat ini:")
            print(f"ID Karyawan : {data_lama.get('id_karyawan', '-')}")
            print(f"Nama        : {data_lama.get('nama', '-')}")
            print(f"Username    : {data_lama.get('username', '-')}")
            print(f"Jabatan     : {data_lama.get('jabatan', '-')}")
            print(f"Departemen  : {data_lama.get('departemen', '-')}")
            print(f"Jenis       : {data_lama.get('jenis_karyawan', '-')}")
            print()
            print("Kosongkan input jika data tidak ingin diubah.")
            print("Ketik 0 untuk membatalkan dan kembali.")
            print()

            data_baru = {}

            nama = self.input_teks("Nama baru", boleh_kosong=True)
            if self.is_kembali(nama):
                return

            username = self.input_teks("Username baru", boleh_kosong=True)
            if self.is_kembali(username):
                return

            email = self.input_teks("Email baru", boleh_kosong=True)
            if self.is_kembali(email):
                return

            no_telepon = self.input_teks("No. telepon baru", boleh_kosong=True)
            if self.is_kembali(no_telepon):
                return

            jabatan = self.input_teks("Jabatan baru", boleh_kosong=True)
            if self.is_kembali(jabatan):
                return

            departemen = self.input_teks("Departemen baru", boleh_kosong=True)
            if self.is_kembali(departemen):
                return

            alamat = self.input_teks("Alamat baru", boleh_kosong=True)
            if self.is_kembali(alamat):
                return

            if nama:
                data_baru["nama"] = nama
            if username:
                data_baru["username"] = username
            if email:
                data_baru["email"] = email
            if no_telepon:
                data_baru["no_telepon"] = no_telepon
            if jabatan:
                data_baru["jabatan"] = jabatan
            if departemen:
                data_baru["departemen"] = departemen
            if alamat:
                data_baru["alamat"] = alamat

            if self.konfirmasi("Apakah ingin mengubah password?"):
                password_baru = self.input_password_kembali("Password baru")
                if password_baru is None:
                    return
                data_baru["password"] = password_baru

            if self.konfirmasi("Apakah ingin mengubah gaji pokok?"):
                gaji_baru = self.input_angka_kembali("Gaji pokok baru")
                if gaji_baru is None:
                    return
                data_baru["gaji_pokok"] = gaji_baru

            if not data_baru:
                self.tampilkan_pesan_warning("Tidak ada data yang diubah.")
                self.jeda()
                return

            if not self.konfirmasi("Simpan perubahan data karyawan?"):
                self.tampilkan_pesan_info("Perubahan data dibatalkan.")
                self.jeda()
                return

            berhasil = self.karyawan_service.ubah_karyawan(id_karyawan, data_baru)

            if berhasil:
                self.tampilkan_pesan_sukses("Data karyawan berhasil diubah.")
            else:
                self.tampilkan_pesan_error("Data karyawan gagal diubah.")

            self.jeda()
            return

    def nonaktifkan_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("Masukkan ID karyawan yang akan dinonaktifkan")
            if id_karyawan is None:
                return

            data = self.karyawan_service.cari_karyawan_by_id(id_karyawan)

            if data is None:
                self.tampilkan_pesan_error("Data karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            print()
            print(f"ID Karyawan : {data.get('id_karyawan', '-')}")
            print(f"Nama        : {data.get('nama', '-')}")
            print(f"Status      : {'Aktif' if data.get('status_aktif', True) else 'Nonaktif'}")
            print()

            if not self.konfirmasi("Yakin ingin menonaktifkan karyawan ini?"):
                self.tampilkan_pesan_info("Proses dibatalkan.")
                self.jeda()
                return

            berhasil = self.karyawan_service.nonaktifkan_karyawan(id_karyawan)

            if berhasil:
                self.tampilkan_pesan_sukses("Karyawan berhasil dinonaktifkan.")
            else:
                self.tampilkan_pesan_error("Karyawan gagal dinonaktifkan.")

            self.jeda()
            return

    def aktifkan_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("Masukkan ID karyawan yang akan diaktifkan")
            if id_karyawan is None:
                return

            data = self.karyawan_service.cari_karyawan_by_id(id_karyawan)

            if data is None:
                self.tampilkan_pesan_error("Data karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            print()
            print(f"ID Karyawan : {data.get('id_karyawan', '-')}")
            print(f"Nama        : {data.get('nama', '-')}")
            print(f"Status      : {'Aktif' if data.get('status_aktif', True) else 'Nonaktif'}")
            print()

            if not self.konfirmasi("Yakin ingin mengaktifkan karyawan ini?"):
                self.tampilkan_pesan_info("Proses dibatalkan.")
                self.jeda()
                return

            berhasil = self.karyawan_service.aktifkan_karyawan(id_karyawan)

            if berhasil:
                self.tampilkan_pesan_sukses("Karyawan berhasil diaktifkan.")
            else:
                self.tampilkan_pesan_error("Karyawan gagal diaktifkan.")

            self.jeda()
            return

    def hapus_karyawan(self) -> None:
        while True:
            self.tampilkan_header()
            self.tampilkan_petunjuk_kembali()

            id_karyawan = self.input_teks_kembali("Masukkan ID karyawan yang akan dihapus")
            if id_karyawan is None:
                return

            data_karyawan = self.karyawan_service.cari_karyawan_by_id(id_karyawan)

            if data_karyawan is None:
                self.tampilkan_pesan_error("Data karyawan tidak ditemukan.")

                if not self.konfirmasi("Ingin mencoba ID lain?"):
                    return

                continue

            print()
            print("Data Karyawan yang Akan Dihapus")
            print(f"ID Karyawan : {data_karyawan.get('id_karyawan', '-')}")
            print(f"Nama        : {data_karyawan.get('nama', '-')}")
            print(f"Jabatan     : {data_karyawan.get('jabatan', '-')}")
            print(f"Departemen  : {data_karyawan.get('departemen', '-')}")
            print(f"Jenis       : {data_karyawan.get('jenis_karyawan', '-')}")
            print()

            if not self.konfirmasi("Yakin ingin menghapus data karyawan ini?"):
                self.tampilkan_pesan_info("Proses hapus data dibatalkan.")
                self.jeda()
                return

            berhasil = self.karyawan_service.hapus_karyawan(id_karyawan)

            if berhasil:
                self.tampilkan_pesan_sukses("Data karyawan berhasil dihapus.")
            else:
                self.tampilkan_pesan_error("Data karyawan gagal dihapus.")

            self.jeda()
            return

    def pilih_jenis_karyawan(self) -> Optional[str]:
        print()
        print("Pilih Jenis Karyawan")
        print("0. Kembali")
        print("1. Tetap")
        print("2. Kontrak")
        print("3. Magang")
        print()

        pilihan = self.input_pilihan(0, 3)

        if pilihan == 0:
            return None

        if pilihan == 1:
            return Karyawan.JENIS_TETAP

        if pilihan == 2:
            return Karyawan.JENIS_KONTRAK

        return Karyawan.JENIS_MAGANG

    def buat_rows_karyawan(self, data_karyawan: list) -> list:
        rows = []

        for data in data_karyawan:
            rows.append([
                data.get("id_karyawan", "-"),
                data.get("nama", "-"),
                data.get("jabatan", "-"),
                data.get("departemen", "-"),
                data.get("jenis_karyawan", "-"),
                "Aktif" if data.get("status_aktif", True) else "Nonaktif"
            ])

        return rows