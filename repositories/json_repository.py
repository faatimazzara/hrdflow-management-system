import json
import os
from typing import Dict, List, Optional, Any


class JsonRepository:
    def __init__(self, file_path: str) -> None:
        self.file_path = file_path
        self._pastikan_file_ada()

    def _pastikan_file_ada(self) -> None:
        folder = os.path.dirname(self.file_path)

        if folder and not os.path.exists(folder):
            os.makedirs(folder)

        if not os.path.exists(self.file_path):
            with open(self.file_path, "w", encoding="utf-8") as file:
                json.dump([], file, indent=4)

    def baca_data(self) -> List[Dict[str, Any]]:
        try:
            with open(self.file_path, "r", encoding="utf-8") as file:
                data = json.load(file)

                if isinstance(data, list):
                    return data

                return []

        except json.JSONDecodeError:
            return []

        except FileNotFoundError:
            self._pastikan_file_ada()
            return []

    def simpan_data(self, data: List[Dict[str, Any]]) -> None:
        if not isinstance(data, list):
            raise TypeError("Data yang disimpan harus berupa list.")

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def tambah_data(self, data_baru: Dict[str, Any]) -> None:
        if not isinstance(data_baru, dict):
            raise TypeError("Data baru harus berupa dictionary.")

        data = self.baca_data()
        data.append(data_baru)
        self.simpan_data(data)

    def cari_data_by_field(
        self,
        nama_field: str,
        nilai: Any
    ) -> Optional[Dict[str, Any]]:
        for data in self.baca_data():
            if data.get(nama_field) == nilai:
                return data

        return None

    def filter_data_by_field(
        self,
        nama_field: str,
        nilai: Any
    ) -> List[Dict[str, Any]]:
        return [
            data
            for data in self.baca_data()
            if data.get(nama_field) == nilai
        ]

    def ubah_data_by_field(
        self,
        nama_field: str,
        nilai: Any,
        data_baru: Dict[str, Any]
    ) -> bool:
        if not isinstance(data_baru, dict):
            raise TypeError("Data baru harus berupa dictionary.")

        data_lama = self.baca_data()

        for index, data in enumerate(data_lama):
            if data.get(nama_field) == nilai:
                data_lama[index] = data_baru
                self.simpan_data(data_lama)
                return True

        return False

    def hapus_data_by_field(self, nama_field: str, nilai: Any) -> bool:
        data_lama = self.baca_data()
        data_baru = [
            data
            for data in data_lama
            if data.get(nama_field) != nilai
        ]

        if len(data_lama) == len(data_baru):
            return False

        self.simpan_data(data_baru)
        return True

    def data_sudah_ada(self, nama_field: str, nilai: Any) -> bool:
        return self.cari_data_by_field(nama_field, nilai) is not None

    def hitung_data(self) -> int:
        return len(self.baca_data())

    def kosongkan_data(self) -> None:
        self.simpan_data([])