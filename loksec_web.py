import socket
import urllib.request
import urllib.parse
import sys

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"

BANNER = f"""{CYAN}
██╗      ██████╗ ██╗███████╗███████╗██╗██╗  ██╗███████╗██████╗ 
██║     ██╔═══██╗██║██╔════╝██╔════╝██║██║  ██║██╔════╝██╔══██╗
██║     ██║   ██║██║███████╗█████╗  ██║██║  ██║█████╗  ██████╔╝
██║     ██║   ██║██║╚════██║██╔══╝  ██║██║  ██║██╔══╝  ██╔══██╗
███████╗╚██████╔╝██║███████║███████╗██║███████║███████╗██████╔╝
╚══════╝ ╚═════╝ ╚═╝╚══════╝╚══════╝╚═╝╚══════╝╚══════╝╚═════╝ 
             [ Web Recon & Security Headers Audit ]
{RESET}"""

def audit_web(target):
    print(BANNER)
    if not target.startswith("http://") and not target.startswith("https://"):
        target = "https://" + target

    parsed_url = urllib.parse.urlparse(target)
    hostname = parsed_url.netloc or parsed_url.path

    print(f"{YELLOW}[*] Анализ целевого ресурса:{RESET} {target}")
    
    # 1. Поиск IP-адреса
    try:
        ip = socket.gethostbyname(hostname)
        print(f"{GREEN}[+] IP-адрес сервера:{RESET} {ip}\n")
    except Exception as e:
        print(f"{RED}[!] Не удалось определить IP-адрес: {e}{RESET}\n")

    # 2. Проверка HTTP-заголовков безопасности
    print(f"{YELLOW}[*] Проверка заголовков безопасности (Security Headers)...{RESET}")
    try:
        req = urllib.request.Request(
            target, 
            headers={'User-Agent': 'Mozilla/5.0 (Loksec Web Recon V1.0)'}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            headers = dict(response.info())
            
            server = headers.get('Server', 'Скрыт / Не определен')
            print(f"{CYAN}[i] Веб-сервер / ПО:{RESET} {server}\n")
            
            sec_headers = {
                'Strict-Transport-Security': 'Защита от MITM и принудительный HTTPS (HSTS)',
                'Content-Security-Policy': 'Защита от XSS и инъекций (CSP)',
                'X-Frame-Options': 'Защита от Clickjacking',
                'X-Content-Type-Options': 'Защита от MIME-sniffing',
                'X-XSS-Protection': 'Базовый фильтр XSS'
            }

            passed = 0
            for header, desc in sec_headers.items():
                if header.lower() in [h.lower() for h in headers.keys()]:
                    val = [v for k, v in headers.items() if k.lower() == header.lower()][0]
                    print(f"{GREEN}[✓] {header}:{RESET} Найден ({val})")
                    passed += 1
                else:
                    print(f"{RED}[✕] {header}:{RESET} Отсутствует! ({desc})")

            print(f"\n{YELLOW}=========================================={RESET}")
            print(f"Результат OpSec-аудита: {passed}/{len(sec_headers)} заголовков активны.")
            print(f"{YELLOW}=========================================={RESET}")

    except Exception as e:
        print(f"{RED}[!] Ошибка при подключении к веб-серверу: {e}{RESET}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        domain = sys.argv[1]
    else:


cat << 'EOF' > loksec.py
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
