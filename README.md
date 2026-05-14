# HRDFlow

**HRDFlow** adalah aplikasi sederhana berbasis Python yang digunakan untuk membantu pengelolaan data HRD, seperti data karyawan, absensi, penggajian, slip gaji, laporan, dan dashboard sistem.

Aplikasi ini dibuat menggunakan konsep **Pemrograman Berorientasi Objek (OOP)** dengan menerapkan:

- **Inheritance**
- **super() Function**
- **Subtyping**

HRDFlow memiliki beberapa jenis karyawan, yaitu karyawan tetap, karyawan kontrak, karyawan magang, dan karyawan freelance. Setiap jenis karyawan memiliki perhitungan gaji yang berbeda, tetapi tetap dapat diproses sebagai bagian dari class induk `Karyawan`.

Data pada aplikasi disimpan menggunakan file **JSON**, sehingga data karyawan, absensi, dan gaji tetap tersimpan meskipun program ditutup.

## Fitur Utama

- Mengelola data karyawan
- Mengelola absensi karyawan
- Mengelola gaji karyawan
- Mencetak slip gaji
- Menampilkan laporan HRD
- Menampilkan dashboard sistem