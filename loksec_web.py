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
    
    try:
        ip = socket.gethostbyname(hostname)
        print(f"{GREEN}[+] IP-адрес сервера:{RESET} {ip}\n")
    except Exception as e:
        print(f"{RED}[!] Не удалось определить IP-адрес: {e}{RESET}\n")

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
        domain = input(f"{CYAN}Введите домен или URL (например, google.com): {RESET}").strip()
    
    if domain:
        audit_web(domain)
