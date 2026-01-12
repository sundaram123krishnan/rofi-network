# Rofi WiFi Manager

A simple rofi-based WiFi manager for my own personal use. 

## Installation

```bash
git clone https://github.com/sundaram123krishnan/rofi-network.git
cd rofi-network
sudo pip install .
```

## Usage

Simply run the command:

```bash
rofi-wifi
```

### Features
- **Connect**: Select a network to connect. If secured, you will be prompted for a password.
- **Switch**: Select a different network to switch immediately.
- **Disconnect**: Select the currently connected network or use the "Disconnect" option.
- **Toggle**: Turn WiFi on/off.
- **Manual**: Connect to hidden networks.

## Configuration

### Hyprland

Add this line to your `~/.config/hypr/hyprland.conf` to bind it to `Super + W`:

```ini
bind = $mainMod, W, exec, rofi-wifi
```

## Credits

Built with using [rofi](https://github.com/davatorium/rofi) and NetworkManager.