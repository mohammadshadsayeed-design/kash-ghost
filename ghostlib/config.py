# KashGhost Configuration 2026
import os

# This ensures the log always goes to your folder
BASE_DIR = "/home/kashif/KashGhost"
DEFAULT_INTERFACE = "eth0"
CONTROL_PORT = 9051
LOG_FILE = os.path.join(BASE_DIR, "kash_activity.log")
VERSION = "1.0.0"
