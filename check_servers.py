'''import os 

ip = "8.8.8.8"
response = os.system(f"ping -n 1 {ip}")

if response == 0:
    print(f"{ip} is reachable")
else:
    print(f"{ip} is not reachable")'''
'''import os

servers = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]

for ip in servers:
    response = os.system(f"ping -n 1 {ip}")

    if response == 0:
        print(f"{ip} is reachable")
    else:
        print(f"{ip} is not reachable")'''
'''import os 

def is_server_reachable(ip):
    response = os.system(f"ping -n 1 {ip}") == 0

    servers = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]
    for ip in servers:
        if is_server_reachable(ip):
            print(f"{ip} is reachable")
        else:
            print(f"{ip} is not reachable")'''
import os
import platform

def is_reachable(ip):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = f"ping {param} 1 {ip}"
    command += " >nul" if platform.system().lower() == "windows" else " >/dev/null 2>&1"
    return os.system(command) == 0

servers = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]

for ip in servers:
    if is_reachable(ip):
        print(f"{ip} is reachable")
    else:
        print(f"{ip} is not reachable")