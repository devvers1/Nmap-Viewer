
import nmap
import ipaddress

scanner = nmap.PortScanner()

ip = input("Introduce la IP: ").strip()

try:
    ipaddress.ip_address(ip)

    print("\nEscaneando...\n")

    scanner.scan(
        hosts=ip,
        ports="1-1024",
        arguments="-sT -T3",
        timeout=120
    )

    if not scanner.all_hosts():
        print("No se encontraron resultados.")
    else:
        for host in scanner.all_hosts():
            print("IP:", host)
            print("Estado:", scanner[host].state())

            for protocol in scanner[host].all_protocols():
                for port in sorted(scanner[host][protocol]):
                    data = scanner[host][protocol][port]

                    print(f"\nPuerto: {port}")
                    print("Estado:", data["state"])
                    print("Servicio:", data["name"])

except ValueError:
    print("IP no válida.")

except nmap.PortScannerError as e:
    print("Error de Nmap:", e)

except Exception as e:
    print("Error:", e)
