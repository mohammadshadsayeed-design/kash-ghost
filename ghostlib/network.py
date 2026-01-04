import subprocess
import random

def get_random_mac():
    return "00:" + ":".join(["%02x" % random.randint(0, 255) for _ in range(5)])

def change_mac(interface):
    new_mac = get_random_mac()
    print(f"[!] Target MAC: {new_mac}")
    subprocess.call(["sudo", "ip", "link", "set", "dev", interface, "down"])
    subprocess.call(["sudo", "ip", "link", "set", "dev", interface, "address", new_mac])
    subprocess.call(["sudo", "ip", "link", "set", "dev", interface, "up"])
    return new_mac
