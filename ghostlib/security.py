import subprocess

def enable_killswitch():
    print("[!] Enabling Firewall Kill-Switch (Allowing only Tor)...")
    # Flush existing rules
    subprocess.call(["sudo", "iptables", "-F"])
    # Allow loopback
    subprocess.call(["sudo", "iptables", "-A", "OUTPUT", "-o", "lo", "-j", "ACCEPT"])
    # Allow Tor traffic (standard Tor port 9050/9051)
    subprocess.call(["sudo", "iptables", "-A", "OUTPUT", "-m", "owner", "--uid-owner", "debian-tor", "-j", "ACCEPT"])
    # Reject everything else
    subprocess.call(["sudo", "iptables", "-P", "OUTPUT", "DROP"])

def disable_killswitch():
    print("[+] Disabling Kill-Switch... Restoring normal traffic.")
    subprocess.call(["sudo", "iptables", "-P", "OUTPUT", "ACCEPT"])
    subprocess.call(["sudo", "iptables", "-F"])
