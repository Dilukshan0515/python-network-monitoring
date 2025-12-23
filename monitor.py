import os
import time
from datetime import datetime

import subprocess

import subprocess
import time

def ping_device(ip):
    start_time = time.time()

    result = subprocess.run(
        ["ping", "-n", "1", ip],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    end_time = time.time()
    response_time = round((end_time - start_time) * 1000, 2)

    if result.returncode == 0:
        return f"UP ({response_time} ms)"
    else:
        return "DOWN"



def read_devices():
    with open("devices.txt","r") as file:
        return[line.strip() for line in file if line.strip()]

from datetime import datetime

def log_status(ip, status):
    with open("network_log.txt", "a") as log:
        log.write(f"{datetime.now()} | {ip} | {status}\n")


def monitor():
    devices = read_devices()
    print("Starting Network Monitoring...\n")

    for ip in devices:
        status = ping_device(ip)
        print(f"{ip} is {status}")
        log_status(ip, status)




if __name__ == "__main__":
    while True:
        monitor()
        time.sleep(10)


