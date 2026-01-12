"""Network data model and WiFi operations using nmcli."""

import subprocess
from dataclasses import dataclass
from typing import Optional, List

from .config import ICONS
from .utils import run_command, notify


@dataclass
class Network:
    ssid: str
    signal: int
    security: str
    in_use: bool
    bssid: str = ""

    @property
    def is_secured(self) -> bool:
        return bool(self.security and self.security != "--")

    @property
    def signal_icon(self) -> str:
        if self.signal >= 75:
            return ICONS["signal_excellent"]
        elif self.signal >= 50:
            return ICONS["signal_good"]
        elif self.signal >= 25:
            return ICONS["signal_fair"]
        return ICONS["signal_weak"]


def get_wifi_status() -> bool:
    result = run_command(["nmcli", "radio", "wifi"])
    return result.stdout.strip() == "enabled"


def get_current_connection() -> Optional[str]:
    result = run_command([
        "nmcli", "-t", "-f", "NAME,TYPE,DEVICE",
        "connection", "show", "--active"
    ])
    
    for line in result.stdout.strip().split("\n"):
        if line:
            parts = line.split(":")
            if len(parts) >= 3 and parts[1] == "802-11-wireless":
                return parts[0]
    return None


def scan_networks() -> List[Network]:
    run_command(["nmcli", "device", "wifi", "rescan"], capture=False)
    
    result = run_command([
        "nmcli", "-t", "-f", "IN-USE,SSID,SIGNAL,SECURITY,BSSID",
        "device", "wifi", "list"
    ])
    
    networks = []
    seen_ssids = set()
    
    for line in result.stdout.strip().split("\n"):
        if not line:
            continue
        
        parts = line.split(":")
        if len(parts) < 4:
            continue
        
        in_use = parts[0] == "*"
        ssid = parts[1]
        
        if not ssid or ssid in seen_ssids:
            continue
        seen_ssids.add(ssid)
        
        try:
            signal = int(parts[2]) if parts[2] else 0
        except ValueError:
            signal = 0
        
        security = parts[3] if len(parts) > 3 else ""
        bssid = parts[4] if len(parts) > 4 else ""
        
        networks.append(Network(
            ssid=ssid, signal=signal, security=security,
            in_use=in_use, bssid=bssid
        ))
    
    networks.sort(key=lambda n: (not n.in_use, -n.signal))
    return networks


def toggle_wifi(enable: bool) -> bool:
    state = "on" if enable else "off"
    result = run_command(["nmcli", "radio", "wifi", state])
    
    if result.returncode == 0:
        notify(f"WiFi turned {state}")
        return True
    notify(f"Failed to turn WiFi {state}", "critical")
    return False


def disconnect() -> bool:
    current = get_current_connection()
    if not current:
        notify("Not connected to any network")
        return False
    
    result = run_command(["nmcli", "connection", "down", current])
    
    if result.returncode == 0:
        notify(f"Disconnected from {current}")
        return True
    notify(f"Failed to disconnect from {current}", "critical")
    return False


def connect_to_network(ssid: str, password: Optional[str] = None) -> bool:
    if password is None:
        result = run_command(["nmcli", "connection", "up", ssid])
        if result.returncode == 0:
            notify(f"Connected to {ssid}")
            return True
        
        result = run_command(["nmcli", "device", "wifi", "connect", ssid])
        if result.returncode == 0:
            notify(f"Connected to {ssid}")
            return True
        return False
    
    result = run_command([
        "nmcli", "device", "wifi", "connect", ssid,
        "password", password
    ])
    
    if result.returncode == 0:
        notify(f"Connected to {ssid}")
        return True
    notify(f"Failed to connect to {ssid}", "critical")
    return False


def is_known_network(ssid: str) -> bool:
    result = run_command(["nmcli", "-t", "-f", "NAME", "connection", "show"])
    return ssid in result.stdout.strip().split("\n")
