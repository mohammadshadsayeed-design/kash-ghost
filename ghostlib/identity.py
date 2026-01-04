from stem import Signal
from stem.control import Controller
from .monitor import log_event

def renew_ip():
    """Signals Tor to change the circuit and IP."""
    try:
        with Controller.from_port(port=9051) as controller:
            controller.authenticate()
            controller.signal(Signal.NEWNYM)
            log_event("Identity Rotated: New Tor circuit established.")
            return True
    except Exception as e:
        log_event(f"Rotation Error: {e}")
        return False
