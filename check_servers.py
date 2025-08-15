import os

ip = "8.8.8.8"
response = os.system(f"ping -n 1 {ip}")

if response == 0:
    print(f"{ip} is reachable")
else:
    print(f"{ip} is not reachable")