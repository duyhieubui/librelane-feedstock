"""Check that the published native tools run together in a Windows environment."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import klayout.db
import libparse
from pyosys import libyosys


def check(command, *args, cwd, expected=None):
    executable = shutil.which(command)
    if executable is None:
        raise RuntimeError(f"Missing executable: {command}")
    result = subprocess.run(
        [executable, *map(str, args)], cwd=cwd, check=True,
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        encoding="utf-8", errors="replace",
    )
    print(result.stdout)
    if expected is not None and expected not in result.stdout:
        raise RuntimeError(f"{command} did not report {expected!r}")


def main():
    os.environ["QT_QPA_PLATFORM"] = "offscreen"
    libyosys.Design()
    klayout.db.Layout()
    recipe = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "smoke.v").write_text("module smoke(input wire a, output wire y); assign y = ~a; endmodule\n", encoding="ascii")
        check("yosys", "-Q", "-y", recipe / "yosys-smoke.py", cwd=tmp, expected="Found and reported 0 problems")
        verilator = "verilator_bin.exe" if sys.platform == "win32" else "verilator"
        waiver = Path(tmp, "lint output.vlt")
        check(verilator, "--lint-only", "--waiver-output", waiver, "smoke.v", cwd=tmp)
        if not waiver.is_file():
            raise RuntimeError("Verilator did not write the requested waiver file")
        check("klayout", "-v", cwd=tmp, expected="KLayout")
        check("klayout-ruby", "-b", "-r", recipe / "smoke.drc", cwd=tmp)
        check("magic", "--version", cwd=tmp, expected="8.3.")
        check("netgen", "--version", cwd=tmp, expected="1.5.")
        check("eqy", "--version", cwd=tmp, expected="EQY v0.62")
        check("sby", "--version", cwd=tmp, expected="SBY v0.62")


if __name__ == "__main__":
    main()
