"""DeepXi CLI entrypoint."""

import sys
import subprocess
from pathlib import Path

COMMAND_MAP = {
    "disk-report": "deepxi.commands.disk_report",
    "large-files": "deepxi.commands.large_files",
    "dupes": "deepxi.commands.find_duplicates",
    "ext-stats": "deepxi.commands.ext_stats",
    "recent-large": "deepxi.commands.recent_large",
    "suggest-archive": "deepxi.commands.suggest_archive",
}

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("DeepXi — usage: deepxi <command> [args]\n\nAvailable commands:\n  " + "\n  ".join(COMMAND_MAP.keys()))
        return
    cmd = sys.argv[1]
    if cmd not in COMMAND_MAP:
        print(f"Unknown command: {cmd}\nAvailable: {', '.join(COMMAND_MAP.keys())}")
        sys.exit(2)
    module = COMMAND_MAP[cmd]
    args = sys.argv[2:]
    # run the module as a script: python -m deepxi.commands.disk_report ...
    subprocess.run([sys.executable, "-m", module, *args], check=False)
