"""Main entry point for rofi-wifi."""

from .config import (
    OPTION_TOGGLE_ON, OPTION_TOGGLE_OFF, OPTION_DISCONNECT,
    OPTION_RESCAN, OPTION_MANUAL
)
from .network import (
    get_wifi_status, get_current_connection, scan_networks,
    toggle_wifi, disconnect, connect_to_network, is_known_network
)
from .rofi import (
    show_rofi, show_password_prompt, show_manual_ssid_prompt,
    format_network_entry, parse_network_from_entry
)


def main():
    wifi_enabled = get_wifi_status()
    options = []
    networks = []
    
    if wifi_enabled:
        networks = scan_networks()
        
        for network in networks:
            options.append(format_network_entry(network))
        
        options.append("")
        options.append(OPTION_RESCAN)
        
        if get_current_connection():
            options.append(OPTION_DISCONNECT)
        
        options.append(OPTION_MANUAL)
        options.append(OPTION_TOGGLE_OFF)
    else:
        options.append(OPTION_TOGGLE_ON)
    
    active_index = 0
    for i, network in enumerate(networks):
        if network.in_use:
            active_index = i
            break
            
    selection = show_rofi(options, active_index=active_index)
    
    if not selection:
        return
    
    if selection == OPTION_TOGGLE_ON:
        toggle_wifi(True)
    elif selection == OPTION_TOGGLE_OFF:
        toggle_wifi(False)
    elif selection == OPTION_DISCONNECT:
        disconnect()
    elif selection == OPTION_RESCAN:
        main()
    elif selection == OPTION_MANUAL:
        ssid = show_manual_ssid_prompt()
        if ssid:
            password = show_password_prompt(ssid)
            if password:
                connect_to_network(ssid, password)
    else:
        network = parse_network_from_entry(selection, networks)
        if network:
            if network.in_use:
                disconnect()
            else:
                # Try to connect using existing profile or open network
                if connect_to_network(network.ssid):
                    return
                
                # If failed and secured, prompt for password
                if network.is_secured:
                    password = show_password_prompt(network.ssid)
                    if password:
                        connect_to_network(network.ssid, password)
