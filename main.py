import socket
from concurrent.futures import ThreadPoolExecutor

def scan_port(target, port):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.5)
        result = s.connect_ex((target, port))
        if result == 0:
            try:
                # Пробуем получить баннер (название службы)
                banner = s.recv(1024).decode().strip()
                print(f"[!] Порт {port:5d} : ОТКРЫТ | Служба: {banner}")
            except:
                print(f"[!] Порт {port:5d} : ОТКРЫТ")
        s.close()
    except:
        pass

def main():
    print("=" * 45)
    print("        LOKSEK FAST PORT SCANNER V2.0       ")
    print("=" * 45)
    
    target = input("\nВведи IP или сайт (напр. scanme.nmap.org): ")
    print(f"\n[+] Запуск многопоточного сканирования {target}...\n")
    
    # Сканируем первые 100 популярных портов в 50 потоков
    with ThreadPoolExecutor(max_workers=50) as executor:
        for port in range(1, 101):
            executor.submit(scan_port, target, port)
            
    print("\n[+] Сканирование завершено!")

if __name__ == "__main__":
    main()


