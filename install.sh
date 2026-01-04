#!/bin/bash

echo "🚀 Installing KashGhost as a Global Tool..."

# 1. Install System Dependencies
sudo apt update && sudo apt install tor -y

# 2. Automate Tor Configuration (The "Fix")
echo "[*] Configuring Tor for Identity Rotation..."
TOR_CONFIG="/etc/tor/torrc"

# Function to safely add lines if they don't exist
add_tor_config() {
    if ! sudo grep -q "^$1" "$TOR_CONFIG"; then
        sudo bash -c "echo '$1' >> $TOR_CONFIG"
    fi
}

add_tor_config "ControlPort 9051"
add_tor_config "CookieAuthentication 1"

# Restart Tor instance to apply changes
sudo systemctl restart tor@default.service

# 3. Setup Project Environment
cd "$(dirname "$0")"
python3 -m venv venv
./venv/bin/pip install -r requirements.txt

# 4. Create the Global Shortcut
cat <<INNER_EOF > kashghost
#!/bin/bash
sudo $(pwd)/venv/bin/python3 $(pwd)/main.py "\$@"
INNER_EOF

chmod +x kashghost
sudo ln -sf $(pwd)/kashghost /usr/local/bin/kashghost

echo "✅ KashGhost is now fully installed and configured!"
echo "💡 Usage: sudo kashghost start"
