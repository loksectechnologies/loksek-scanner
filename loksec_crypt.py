import os
import sys
import base64
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
==================================================
           L O K S E C   C R Y P T
      [ AES-256-GCM File Encryption Tool ]
==================================================
{RESET}"""

def derive_key(passphrase: str) -> bytes:
    """Генерация 256-битного AES ключа из пароля через SHA-256"""
    return hashlib.sha256(passphrase.encode('utf-8')).digest()

def encrypt_file(filepath: str, passphrase: str):
    if not os.path.exists(filepath):
        print(f"{RED}[!] Ошибка: Файл '{filepath}' не найден!{RESET}")
        return

    try:
        key = derive_key(passphrase)
        aesgcm = AESGCM(key)
        nonce = os.urandom(12)

        with open(filepath, 'rb') as f:
            data = f.read()

        ciphertext = aesgcm.encrypt(nonce, data, None)
        out_filepath = filepath + ".loksec"

        with open(out_filepath, 'wb') as f:
            f.write(nonce + ciphertext)

        print(f"{GREEN}[✓] Файл успешно зашифрован:{RESET} {out_filepath}")
    except Exception as e:
        print(f"{RED}[!] Ошибка шифрования: {e}{RESET}")

def decrypt_file(filepath: str, passphrase: str):
    if not os.path.exists(filepath):
        print(f"{RED}[!] Ошибка: Файл '{filepath}' не найден!{RESET}")
        return

    try:
        key = derive_key(passphrase)
        aesgcm = AESGCM(key)

        with open(filepath, 'rb') as f:
            file_data = f.read()

        nonce = file_data[:12]
        ciphertext = file_data[12:]

        decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)

        out_filepath = filepath.replace(".loksec", ".decrypted") if filepath.endswith(".loksec") else filepath + ".dec"

        with open(out_filepath, 'wb') as f:
            f.write(decrypted_data)

        print(f"{GREEN}[✓] Файл успешно расшифрован:{RESET} {out_filepath}")
    except Exception as e:
        print(f"{RED}[!] Ошибка расшифровки (неверный пароль или поврежден файл): {e}{RESET}")

def main():
    print(BANNER)
    print(f"{YELLOW}[1]{RESET} {GREEN}Зашифровать файл{RESET}")
    print(f"{YELLOW}[2]{RESET} {GREEN}Расшифровать файл (.loksec){RESET}")
    print(f"{YELLOW}[0]{RESET} {RED}Назад{RESET}\n")

    choice = input(f"{CYAN}loksec-crypt > {RESET}").strip()

    if choice == "1":
        file_path = input(f"{CYAN}Укажите путь к файлу: {RESET}").strip()
        pwd = input(f"{CYAN}Введите секретный пароль: {RESET}").strip()
        if file_path and pwd:
            encrypt_file(file_path, pwd)
    elif choice == "2":
        file_path = input(f"{CYAN}Укажите путь к файлу (.loksec): {RESET}").strip()
        pwd = input(f"{CYAN}Введите секретный пароль: {RESET}").strip()
        if file_path and pwd:
            decrypt_file(file_path, pwd)

if __name__ == "__main__":
    main()
