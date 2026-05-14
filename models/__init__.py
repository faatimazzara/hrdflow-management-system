"""
Folder models berisi seluruh class utama dalam aplikasi
HRD Payroll CLI Management System.

Folder ini digunakan untuk merepresentasikan objek-objek penting
dalam sistem, seperti:
- Pengguna
- Admin HRD
- Manajer
- Karyawan
- Karyawan Tetap
- Karyawan Kontrak
- Karyawan Magang
- Absensi
- Lembur
- Payroll
- Laporan

File __init__.py ini berfungsi agar folder models dikenali sebagai package Python.
Selain itu, file ini juga mempermudah proses import class dari folder lain.
"""

from .pengguna import Pengguna
from .admin_hrd import AdminHRD
from .manajer import Manajer

from .karyawan import Karyawan
from .karyawan_tetap import KaryawanTetap
from .karyawan_kontrak import KaryawanKontrak
from .karyawan_magang import KaryawanMagang

from .absensi import Absensi
from .lembur import Lembur
from .payroll import Payroll
from .laporan import Laporan


__all__ = [
    "Pengguna",
    "AdminHRD",
    "Manajer",
    "Karyawan",
    "KaryawanTetap",
    "KaryawanKontrak",
    "KaryawanMagang",
    "Absensi",
    "Lembur",
    "Payroll",
    "Laporan",
]