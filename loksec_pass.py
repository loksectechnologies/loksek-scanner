import secrets
import string
import math
import sys

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
==================================================
           L O K S E C   P A S S
     [ Password Generator & Entropy Checker ]
==================================================
{RESET}"""

def calculate_entropy(password: str) -> float:
    """Расчет энтропии пароля в битах"""
    pool_size = 0
    if any(c in string.ascii_lowercase for c in password):
        pool_size += 26
    if any(c in string.ascii_uppercase for c in password):
        pool_size += 26
    if any(c in string.digits for c in password):
        pool_size += 10
    if any(c in string.punctuation for c in password):
        pool_size += 32

    if pool_size == 0 or len(password) == 0:
        return 0.0

    entropy = len(password) * math.log2(pool_size)
    return round(entropy, 2)

def generate_password(length=20):
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return password

def main():
    print(BANNER)
    print(f"{YELLOW}[1]{RESET} {GREEN}Сгенерировать криптостойкий пароль{RESET}")
    print(f"{YELLOW}[2]{RESET} {GREEN}Проверить стойкость (энтропию) пароля{RESET}")
    print(f"{YELLOW}[0]{RESET} {RED}Назад{RESET}\n")

    choice = input(f"{CYAN}loksec-pass > {RESET}").strip()

    if choice == "1":
        try:
            length_input = input(f"{CYAN}Длина пароля (по умолчанию 20): {RESET}").strip()
            length = int(length_input) if length_input else 20
            pwd = generate_password(length)
            entropy = calculate_entropy(pwd)
            print(f"\n{GREEN}[✓] Сгенерированный пароль:{RESET} {pwd}")
            print(f"{CYAN}[i] Энтропия:{RESET} {entropy} бит (Стойкость: Высокая)")
        except ValueError:
            print(f"{RED}[!] Неверная длина.{RESET}")
            
    elif choice == "2":
        pwd = input(f"{CYAN}Введите пароль для проверки: {RESET}").strip()
        if pwd:
            entropy = calculate_entropy(pwd)
            print(f"\n{CYAN}[i] Энтропия пароля:{RESET} {entropy} бит")
            if entropy < 40:
                print(f"{RED}[✕] Оценка: Опасный (легко ломается брутфорсом){RESET}")
            elif entropy < 60:
                print(f"{YELLOW}[!] Оценка: Средний (приемлемый для бытовых сервисов){RESET}")
            else:
                print(f"{GREEN}[✓] Оценка: Криптостойкий (соответствует стандартам Loksec OpSec){RESET}")

if __name__ == "__main__":
    main()
