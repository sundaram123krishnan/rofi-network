"""Rofi interface functions."""

import subprocess
from typing import Optional, List

from .config import ROFI_PROMPT, ROFI_THEME, ICONS
from .network import Network


def show_rofi(options: List[str], prompt: str = ROFI_PROMPT, active_index: int = 0) -> Optional[str]:
    rofi_cmd = ["rofi", "-dmenu", "-i", "-p", prompt, "-no-custom", "-format", "s", "-a", str(active_index)]
    
    if ROFI_THEME:
        rofi_cmd.extend(["-theme", ROFI_THEME])
    
    try:
        result = subprocess.run(
            rofi_cmd,
            input="\n".join(options),
            capture_output=True,
            text=True,
            check=False
        )
        return result.stdout.rstrip('\n') if result.returncode == 0 else None
    except Exception:
        return None


def show_password_prompt(ssid: str) -> Optional[str]:
    rofi_cmd = ["rofi", "-dmenu", "-p", f"Password for {ssid}", "-password", "-lines", "0"]
    
    if ROFI_THEME:
        rofi_cmd.extend(["-theme", ROFI_THEME])
    
    try:
        result = subprocess.run(rofi_cmd, capture_output=True, text=True, check=False)
        return result.stdout.rstrip('\n') if result.returncode == 0 and result.stdout.strip() else None
    except Exception:
        return None


def show_manual_ssid_prompt() -> Optional[str]:
    rofi_cmd = ["rofi", "-dmenu", "-p", "SSID", "-lines", "0"]
    
    if ROFI_THEME:
        rofi_cmd.extend(["-theme", ROFI_THEME])
    
    try:
        result = subprocess.run(rofi_cmd, capture_output=True, text=True, check=False)
        return result.stdout.rstrip('\n') if result.returncode == 0 and result.stdout.strip() else None
    except Exception:
        return None


def format_network_entry(network: Network) -> str:
    status = ICONS["connected"] if network.in_use else " "
    lock = ICONS["secured"] if network.is_secured else "  "
    return f"{status} {lock} {network.signal_icon} {network.ssid}"


def parse_network_from_entry(entry: str, networks: List[Network]) -> Optional[Network]:
    for network in networks:
        if format_network_entry(network) == entry:
            return network
    return None
