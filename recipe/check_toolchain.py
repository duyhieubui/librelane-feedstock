import os
import shutil
import subprocess

import klayout.db
import libparse
from librelane.flows.classic import Classic


def main():
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    for exe, *args in (
        ("librelane", "--version"),
        ("openroad", "-version"),
        ("sta", "-version"),
        ("yosys", "-Q", "-y", "yosys-smoke.py"),
        ("klayout", "-v"),
        ("klayout-ruby", "-b", "-r", "smoke.drc"),
        ("magic", "-dnull", "-noconsole", "--version"),
        ("netgen", "-batch", "quit"),
        ("verilator", "--version"),
        ("eqy", "--version"),
        ("sby", "--version"),
    ):
        path = shutil.which(exe)
        if path is None:
            raise RuntimeError(f"Missing tool: {exe}")
        subprocess.run([path, *args], check=True, stdin=subprocess.DEVNULL)


if __name__ == "__main__":
    main()
