import hashlib
import os
import hmac


class PasswordHasher:
    ALGORITHM = "pbkdf2_sha256"
    ITERATIONS = 200000

    @staticmethod
    def hash_password(password: str) -> str:
        if not isinstance(password, str) or not password.strip():
            raise ValueError("Password tidak boleh kosong.")

        salt = os.urandom(16).hex()

        password_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            PasswordHasher.ITERATIONS
        ).hex()

        return (
            f"{PasswordHasher.ALGORITHM}$"
            f"{PasswordHasher.ITERATIONS}$"
            f"{salt}$"
            f"{password_hash}"
        )

    @staticmethod
    def is_hash(password_tersimpan: str) -> bool:
        if not isinstance(password_tersimpan, str):
            return False

        bagian = password_tersimpan.split("$")

        return (
            len(bagian) == 4
            and bagian[0] == PasswordHasher.ALGORITHM
            and bagian[1].isdigit()
        )

    @staticmethod
    def cek_password(password_input: str, password_tersimpan: str) -> bool:
        if not PasswordHasher.is_hash(password_tersimpan):
            return False

        try:
            algorithm, iterations, salt, hash_lama = password_tersimpan.split("$")
            iterations = int(iterations)

            if algorithm != PasswordHasher.ALGORITHM:
                return False

            hash_baru = hashlib.pbkdf2_hmac(
                "sha256",
                password_input.encode("utf-8"),
                salt.encode("utf-8"),
                iterations
            ).hex()

            return hmac.compare_digest(hash_baru, hash_lama)

        except Exception:
            return False

    @staticmethod
    def pastikan_hash(password: str) -> str:
        if PasswordHasher.is_hash(password):
            return password

        return PasswordHasher.hash_password(password)