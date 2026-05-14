from typing import Dict, List, Any


class Laporan:
    JENIS_KARYAWAN = "Laporan Karyawan"
    JENIS_ABSENSI = "Laporan Absensi"
    JENIS_LEMBUR = "Laporan Lembur"
    JENIS_PAYROLL = "Laporan Payroll"
    JENIS_STATISTIK = "Statistik HRD"

    JENIS_VALID = [
        JENIS_KARYAWAN,
        JENIS_ABSENSI,
        JENIS_LEMBUR,
        JENIS_PAYROLL,
        JENIS_STATISTIK
    ]

    def __init__(
        self,
        id_laporan: str,
        jenis_laporan: str,
        judul: str,
        tanggal_dibuat: str,
        dibuat_oleh: str,
        data_laporan: List[Dict[str, Any]] | None = None,
        catatan: str = "-"
    ) -> None:
        self.id_laporan = self._validasi_teks(id_laporan, "ID laporan")
        self.jenis_laporan = self._validasi_jenis_laporan(jenis_laporan)
        self.judul = self._validasi_teks(judul, "Judul laporan")
        self.tanggal_dibuat = self._validasi_teks(tanggal_dibuat, "Tanggal dibuat")
        self.dibuat_oleh = self._validasi_teks(dibuat_oleh, "Dibuat oleh")
        self.data_laporan = data_laporan if data_laporan is not None else []
        self.catatan = catatan.strip() if isinstance(catatan, str) and catatan.strip() else "-"

    def _validasi_teks(self, nilai: str, nama_field: str) -> str:
        if not isinstance(nilai, str):
            raise TypeError(f"{nama_field} harus berupa teks.")

        nilai = nilai.strip()

        if not nilai:
            raise ValueError(f"{nama_field} tidak boleh kosong.")

        return nilai

    def _validasi_jenis_laporan(self, jenis_laporan: str) -> str:
        jenis_laporan = self._validasi_teks(jenis_laporan, "Jenis laporan")

        if jenis_laporan not in self.JENIS_VALID:
            raise ValueError(
                f"Jenis laporan tidak valid. Pilih salah satu: {', '.join(self.JENIS_VALID)}"
            )

        return jenis_laporan

    def tambah_data(self, data: Dict[str, Any]) -> None:
        if not isinstance(data, dict):
            raise TypeError("Data laporan harus berupa dictionary.")

        self.data_laporan.append(data)

    def hapus_semua_data(self) -> None:
        self.data_laporan.clear()

    def jumlah_data(self) -> int:
        return len(self.data_laporan)

    def hitung_total_field(self, nama_field: str) -> float:
        total = 0

        for data in self.data_laporan:
            nilai = data.get(nama_field, 0)

            if isinstance(nilai, (int, float)):
                total += nilai

        return float(total)

    def hitung_data_berdasarkan_field(self, nama_field: str, nilai_dicari: Any) -> int:
        jumlah = 0

        for data in self.data_laporan:
            if data.get(nama_field) == nilai_dicari:
                jumlah += 1

        return jumlah

    def ambil_data_by_id(self, nama_field_id: str, nilai_id: str) -> Dict[str, Any] | None:
        for data in self.data_laporan:
            if data.get(nama_field_id) == nilai_id:
                return data

        return None

    def tampilkan_header_laporan(self) -> str:
        return (
            f"ID Laporan     : {self.id_laporan}\n"
            f"Jenis Laporan  : {self.jenis_laporan}\n"
            f"Judul          : {self.judul}\n"
            f"Tanggal Dibuat : {self.tanggal_dibuat}\n"
            f"Dibuat Oleh    : {self.dibuat_oleh}\n"
            f"Jumlah Data    : {self.jumlah_data()}\n"
            f"Catatan        : {self.catatan}"
        )

    def tampilkan_data_laporan(self) -> str:
        if not self.data_laporan:
            return "Belum ada data laporan."

        hasil = []

        for nomor, data in enumerate(self.data_laporan, start=1):
            baris = [f"Data Ke-{nomor}"]

            for key, value in data.items():
                nama_field = key.replace("_", " ").title()
                baris.append(f"{nama_field}: {value}")

            hasil.append("\n".join(baris))

        return "\n\n".join(hasil)

    def tampilkan_laporan(self) -> str:
        return (
            f"{self.tampilkan_header_laporan()}\n\n"
            f"{self.tampilkan_data_laporan()}"
        )

    def ringkasan_laporan(self) -> str:
        return (
            f"{self.id_laporan} | "
            f"{self.jenis_laporan} | "
            f"{self.judul} | "
            f"{self.tanggal_dibuat} | "
            f"{self.jumlah_data()} data"
        )

    def to_dict(self) -> Dict:
        return {
            "id_laporan": self.id_laporan,
            "jenis_laporan": self.jenis_laporan,
            "judul": self.judul,
            "tanggal_dibuat": self.tanggal_dibuat,
            "dibuat_oleh": self.dibuat_oleh,
            "data_laporan": self.data_laporan,
            "catatan": self.catatan
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "Laporan":
        return cls(
            id_laporan=data.get("id_laporan", ""),
            jenis_laporan=data.get("jenis_laporan", ""),
            judul=data.get("judul", ""),
            tanggal_dibuat=data.get("tanggal_dibuat", ""),
            dibuat_oleh=data.get("dibuat_oleh", ""),
            data_laporan=data.get("data_laporan", []),
            catatan=data.get("catatan", "-")
        )

    def __str__(self) -> str:
        return f"{self.judul} - {self.jenis_laporan}"

    def __repr__(self) -> str:
        return (
            f"Laporan("
            f"id_laporan='{self.id_laporan}', "
            f"jenis_laporan='{self.jenis_laporan}', "
            f"judul='{self.judul}', "
            f"jumlah_data={self.jumlah_data()}"
            f")"
        )