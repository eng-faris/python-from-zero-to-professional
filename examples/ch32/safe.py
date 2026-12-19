import hashlib
import hmac
import secrets
from pathlib import Path


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    salt = salt or secrets.token_bytes(16)
    digest = hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1)
    return salt, digest


def check_password(password: str, salt: bytes, digest: bytes) -> bool:
    return hmac.compare_digest(hash_password(password, salt)[1], digest)


def safe_join(base: Path, name: str) -> Path:
    target = (base / name).resolve()
    if not target.is_relative_to(base.resolve()):
        raise ValueError("path escapes the base folder")
    return target


salt, digest = hash_password("correct horse")
print(len(salt), len(digest))
print(check_password("correct horse", salt, digest), check_password("wrong", salt, digest))
print(salt != hash_password("correct horse")[0])
print(len(secrets.token_urlsafe(32)) > 40)

base = Path("demo-data")
print(safe_join(base, "a.txt").name)
try:
    safe_join(base, "../secret.txt")
except ValueError as error:
    print("ValueError:", error)
