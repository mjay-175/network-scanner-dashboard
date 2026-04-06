import nmap

def scan_network(network="192.168.56.0/24"):
    nm = nmap.PortScanner()
    nm.scan(hosts=network, arguments='-sn')

    hosts = []

    for host in nm.all_hosts():
        hosts.append({
            "ip": host,
            "status": nm[host].state()
        })

    return hosts

if __name__ == "__main__":
    print(scan_network())