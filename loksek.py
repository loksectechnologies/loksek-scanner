import os
import sys

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
██╗      ██████╗ ██╗  ██╗███████╗███████╗██╗  ██╗
██║     ██╔═══██╗██║ ██╔╝██╔════╝██╔════╝██║ ██╔╝
██║     ██║   ██║█████╔╝ ███████╗█████╗  █████╔╝ 
██║     ██║   ██║██╔═██╗ ╚════██║██╔══╝  ██╔═██╗ 
███████╗╚██████╔╝██║  ██╗███████║███████╗██║  ██╗
╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═╝
     [ LOKSEK TECHNOLOGIES - CONTROL CENTER V2.0 ]
{RESET}"""

def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')

def main():
    while True:
        clear_screen()
        print(BANNER)
        print(f"{YELLOW}--- АРСЕНАЛ ИНСТРУМЕНТОВ LOKSEK ---{RESET}\n")
        print(f"  {GREEN}[1]{RESET} Сканер локальной сети (Wi-Fi Ping Scanner)")
        print(f"  {GREEN}[2]{RESET} Сканер портов (Fast Port Scanner & Banner Grabber)")
        print(f"  {RED}[0]{RESET} Выход из системы\n")
        
        choice = input(f"{CYAN}LokSekConsole> {RESET}").strip()
        
        if choice == "1":
            clear_screen()
            os.system("python net_scan.py")
            input(f"\n{YELLOW}Нажмите Enter, чтобы вернуться в меню...{RESET}")
        elif choice == "2":
            clear_screen()
            os.system("python main.py")
            input(f"\n{YELLOW}Нажмите Enter, чтобы вернуться в меню...{RESET}")
        elif choice == "0":
            print(f"\n{RED}[!] Завершение сессии LokTek. До связи, оператор.{RESET}")
            sys.exit()
        else:
            print(f"\n{RED}[!] Неверная команда!{RESET}")
            input(f"{YELLOW}Нажмите Enter для повтора...{RESET}")

if __name__ == "__main__":
    main()
