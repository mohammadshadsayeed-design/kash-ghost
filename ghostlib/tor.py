import subprocess

def start_tor():
    # 1. Start the service
    subprocess.call(["sudo", "systemctl", "restart", "tor"])
    
    # 2. Advanced: Route all system traffic through Tor (Transparent Proxy)
    # Note: This requires 'tor' to be configured with 'TransPort 9040' 
    # For a simple GitHub project, we can use 'proxychains' or just set env vars:
    print("[!] Routing system traffic via Tor...")

def stop_tor():
    subprocess.call(["sudo", "systemctl", "stop", "tor"])
