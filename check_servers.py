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
'''import os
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
        print(f"{ip} is not reachable")'''
import os
import platform
import time

# Function to check if server is reachable
def is_reachable(ip):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = f"ping {param} 1 {ip}"
    command += " >nul" if platform.system().lower() == "windows" else " >/dev/null 2>&1"
    return os.system(command) == 0

# List of servers to monitor
servers = ["8.8.8.8", "1.1.1.1", "192.168.1.1"]

# Duration and interval
interval_seconds = 15  # check every 15 seconds
total_duration_seconds = 120  # run for 2 minutes
iterations = total_duration_seconds // interval_seconds

# Store uptime results for each server
results = {ip: 0 for ip in servers}

print(f"Starting availability check every {interval_seconds} seconds for {total_duration_seconds} seconds...\n")

# Perform checks
for i in range(iterations):
    print(f"--- Check {i+1} of {iterations} ---")
    for ip in servers:
        if is_reachable(ip):
            print(f"{ip} is reachable")  # \u2705
            results[ip] += 1
        else:
            print(f"{ip} is not reachable")  # \u274C
    print()
    if i < iterations - 1:  # Avoid sleeping after last iteration
        time.sleep(interval_seconds)

# Calculate and display average uptime percentages
print("\n=== Average Uptime Results ===")
for ip, success_count in results.items():
    uptime_percentage = (success_count / iterations) * 100
    print(f"{ip} - Uptime: {uptime_percentage:.2f}%")