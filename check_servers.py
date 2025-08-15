'''import os 

ip = "8.8.8.8"
response = os.system(f"ping -n 1 {ip}")

if response == 0:
    print(f"{ip} is reachable")
else:
    print(f"{ip} is not reachable")'''
import os

servers = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]

for ip in servers:
    response = os.system(f"ping -n 1 {ip}")

    if response == 0:
        print(f"{ip} is reachable")
    else:
        print(f"{ip} is not reachable")
