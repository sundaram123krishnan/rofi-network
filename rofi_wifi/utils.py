"""Utility functions for command execution and notifications."""

import subprocess
import sys
from typing import List


def run_command(cmd: List[str], capture: bool = True) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, capture_output=capture, text=True, check=False)
    except Exception as e:
        print(f"Error running command: {e}", file=sys.stderr)
        sys.exit(1)


def notify(message: str, urgency: str = "normal"):
    subprocess.run(
        ["notify-send", "-u", urgency, "WiFi Manager", message],
        check=False
    )
