"""Configuration constants for rofi-wifi."""

ROFI_PROMPT = "WiFi"
ROFI_THEME = ""  # Leave empty for default, or set path to theme file

ICONS = {
    "connected": "✓",
    "secured": "🔒",
    "signal_excellent": "█▆▄▂",
    "signal_good": "▆▄▂_",
    "signal_fair": "▄▂__",
    "signal_weak": "▂___",
    "wifi_on": "󰤨",
    "wifi_off": "󰤭",
}

OPTION_TOGGLE_ON = "  Toggle WiFi On"
OPTION_TOGGLE_OFF = "  Toggle WiFi Off"
OPTION_DISCONNECT = "󰤭  Disconnect"
OPTION_RESCAN = "  Rescan Networks"
OPTION_MANUAL = "󰛳  Connect Manually (Hidden Network)"
