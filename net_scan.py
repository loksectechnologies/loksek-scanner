import os
import platform
import socket
from concurrent.futures import ThreadPoolExecutor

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
     [ LokSek Local Network Scanner V1.0 ]
{RESET}"""

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def ping_host(ip):
    param = "-n 1 -w 500" if platform.system().lower() == "windows" else "-c 1 -W 1"
    response = os.system(f"ping {param} {ip} > /dev/null 2>&1")
    if response == 0:
        print(f"{GREEN}[+] Активное устройство найдено: {ip}{RESET}")
        return ip
    return None

def main():
    print(BANNER)
    local_ip = get_local_ip()
    print(f"{YELLOW}[*] Ваш локальный IP: {local_ip}{RESET}")

    ip_parts = local_ip.split(".")
    if len(ip_parts) != 4 or local_ip == "127.0.0.1":
        print(f"{RED}[!] Не удалось определить локальную Wi-Fi сеть.{RESET}")
        return

    network_prefix = f"{ip_parts[0]}.{ip_parts[1]}.{ip_parts[2]}."
    print(f"{CYAN}[*] Сканирование подсети: {network_prefix}1 - {network_prefix}254...{RESET}\n")

    active_hosts = []
    with ThreadPoolExecutor(max_workers=50) as executor:
        results = executor.map(ping_host, [f"{network_prefix}{i}" for i in range(1, 255)])
        for res in results:
            if res:
                active_hosts.append(res)

    print(f"\n{YELLOW}==========================================")
    print(f"{GREEN}[✓] Сканирование завершено!")
    print(f"{GREEN}[✓] Всего устройств в сети: {len(active_hosts)}")
    print(f"{YELLOW}=========================================={RESET}")

if __name__ == "__main__":
    main()
