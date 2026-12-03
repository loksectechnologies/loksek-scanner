import json
import urllib.request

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
         [ OpSec Security Audit V1.0 ]
{RESET}"""

def check_security():
    print(BANNER)
    print(f"{YELLOW}[*] Выполнение аудита анонимности и сетевого узла...{RESET}\n")
    
    try:
        req = urllib.request.urlopen("http://ip-api.com/json/", timeout=5)
        data = json.loads(req.read().decode('utf-8'))
        
        ip = data.get("query", "Unknown")
        country = data.get("country", "Unknown")
        city = data.get("city", "Unknown")
        isp = data.get("isp", "Unknown")
        org = data.get("org", "Unknown")
        
        print(f"{GREEN}[+] Внешний IP-адрес:{RESET} {ip}")
        print(f"{GREEN}[+] Страна / Город:{RESET} {country}, {city}")
        print(f"{GREEN}[+] Провайдер (ISP):{RESET} {isp}")
        print(f"{GREEN}[+] Организация:{RESET} {org}")
        
        # Индикация возможного использования VPN/Proxy
        print(f"\n{YELLOW}=========================================={RESET}")
        if "vpn" in isp.lower() or "hosting" in isp.lower() or "cloud" in isp.lower() or "proxy" in isp.lower():
            print(f"{GREEN}[✓] СЕТЕВОЙ УЗЕЛ ЗАЩИЩЁН (Обнаружен защищённый канал / VPN){RESET}")
        else:
            print(f"{RED}[!] ВНИМАНИЕ: Определён провайдер общего доступа (Убедись, что VPN активен!){RESET}")
        print(f"{YELLOW}=========================================={RESET}")

    except Exception as e:
        print(f"{RED}[!] Ошибка при проверке внешнего узла: {e}{RESET}")

if __name__ == "__main__":
    check_security()
