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
import os 

def is_server_reachable(ip):
    response = os.system(f"ping -n 1 {ip}") == 0

    servers = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]
    for ip in servers:
        if is_server_reachable(ip):
            print(f"{ip} is reachable")
        else:
            print(f"{ip} is not reachable")
