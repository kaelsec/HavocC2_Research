import random
import string
import tempfile
from pathlib import Path
from docx import Document
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

CURRENT_DIR = Path(tempfile.mkdtemp(prefix="docx_test_"))

KEY = b'0123456789abcdef'
IV = b'1234567890abcdef'


def create_dummy_file(filename, size_kb=10):
    data = ''.join(
        random.choices(
            string.ascii_letters + string.digits,
            k=size_kb * 1024
        )
    )

    doc = Document()
    doc.add_paragraph(data)
    doc.save(filename)

    print(f"[+] DOCX 생성 완료: {filename}")


def simulation():
    filepath = CURRENT_DIR / "dummy1.docx"

    create_dummy_file(filepath)

    plaintext = filepath.read_bytes()

    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    ciphertext = cipher.encrypt(
        pad(plaintext, AES.block_size)
    )

    encrypted_filepath = CURRENT_DIR / "dummy1.docx.enc"
    encrypted_filepath.write_bytes(ciphertext)
import random
import string
import tempfile
from pathlib import Path
from docx import Document
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

CURRENT_DIR = Path(tempfile.mkdtemp(prefix="docx_test_"))

DUMMY_COUNT = 1000
SIZE_KB = 10

KEY = b'0123456789abcdef'
IV = b'1234567890abcdef'


def create_dummy_file(filename, size_kb=SIZE_KB):
    data = ''.join(
        random.choices(
            string.ascii_letters + string.digits,
            k=size_kb * 1024
        )
    )

    doc = Document()
    doc.add_paragraph(data)
    doc.save(filename)

    print(f"[+] DOCX 생성 완료: {filename}")


def encrypt_file(filepath):
    plaintext = filepath.read_bytes()

    cipher = AES.new(KEY, AES.MODE_CBC, IV)
    ciphertext = cipher.encrypt(
        pad(plaintext, AES.block_size)
    )

    encrypted_filepath = filepath.with_suffix(filepath.suffix + ".enc")
    encrypted_filepath.write_bytes(ciphertext)

    print(f"[+] 암호화 완료: {encrypted_filepath}")


def simulation():
    print(f"[+] 작업 디렉토리: {CURRENT_DIR}")

    for i in range(1, DUMMY_COUNT + 1):
        filepath = CURRENT_DIR / f"dummy{i}.docx"
        create_dummy_file(filepath)

    for i in range(1, DUMMY_COUNT + 1):
        filepath = CURRENT_DIR / f"dummy{i}.docx"
        encrypt_file(filepath)

    print(f"[+] 전체 암호화 완료: {DUMMY_COUNT}개")
    print(f"[+] 더미 파일 생성 완료: {DUMMY_COUNT}개")


if __name__ == "__main__":
    simulation()