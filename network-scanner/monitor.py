import time
from scanner import scan_network

previous_hosts = set()

def monitor():
    global previous_hosts

    while True:
        hosts = scan_network()
        current_hosts = set([h["ip"] for h in hosts])

        new_hosts = current_hosts - previous_hosts
        removed_hosts = previous_hosts - current_hosts

        if new_hosts:
            print("🟢 New devices:", new_hosts)

        if removed_hosts:
            print("🔴 Devices left:", removed_hosts)

        previous_hosts = current_hosts
        time.sleep(10)

if __name__ == "__main__":
    monitor()