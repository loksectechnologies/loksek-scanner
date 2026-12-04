import os
import sys

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
  ██╗      ██████╗ ██╗  ██╗███████╗███████╗██████╗ 
  ██║     ██╔═══██╗██║ ██╔╝██╔════╝██╔════╝██╔══██╗
  ██║     ██║   ██║█████╔╝ ███████╗█████╗  ██║  ╚═╝
  ██║     ██║   ██║██╔═██╗ ╚════██║██╔══╝  ██║  ██╗
  ███████╗╚██████╔╝██║  ██╗███████║███████╗╚██████╔╝
  ╚══════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝╚══════╝ ╚═════╝ 
               T E C H N O L O G I E S
          [ Loksec Control Center V1.2 ]
{RESET}"""

def show_menu():
    print(BANNER)
    print(f"{YELLOW}[1]{RESET} {GREEN}Сканер локальной сети (Ping Scanner){RESET}")
    print(f"{YELLOW}[2]{RESET} {GREEN}Сканер портов (Port Scanner & Banner Grabber){RESET}")
    print(f"{YELLOW}[3]{RESET} {GREEN}Аудит анонимности и OpSec (Security Check){RESET}")
    print(f"{YELLOW}[4]{RESET} {GREEN}Веб-разведка и аудит сайтов (Web Recon){RESET}")
    print(f"{YELLOW}[0]{RESET} {RED}Выход{RESET}\n")

def main():
    while True:
        os.system("clear")
        show_menu()
        choice = input(f"{CYAN}Loksec > {RESET}").strip()
        
        if choice == "1":
            os.system("python net_scan.py")
            input(f"\n{YELLOW}Нажмите Enter для возврата в меню...{RESET}")
        elif choice == "2":
            os.system("python main.py")
            input(f"\n{YELLOW}Нажмите Enter для возврата в меню...{RESET}")
        elif choice == "3":
            os.system("python loksec_check.py")
            input(f"\n{YELLOW}Нажмите Enter для возврата в меню...{RESET}")
        elif choice == "4":
            os.system("python loksec_web.py")
            input(f"\n{YELLOW}Нажмите Enter для возврата в меню...{RESET}")
        elif choice == "0":
            print(f"\n{RED}[!] Выход из Loksec Control Center...{RESET}")
            sys.exit(0)
        else:
            print(f"\n{RED}[!] Неверный выбор. Попробуйте снова.{RESET}")
            input(f"\n{YELLOW}Нажмите Enter...{RESET}")

if __name__ == "__main__":
    main()
