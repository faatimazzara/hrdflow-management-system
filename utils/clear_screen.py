import os


class ClearScreen:
    @staticmethod
    def clear() -> None:
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def bersihkan_layar() -> None:
        ClearScreen.clear()

    @staticmethod
    def pause(pesan: str = "Tekan Enter untuk melanjutkan...") -> None:
        input(pesan)