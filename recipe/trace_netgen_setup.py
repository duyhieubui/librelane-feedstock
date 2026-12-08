"""Print the Tcl stack if a PDK Netgen setup command fails during CI."""

from pathlib import Path

import librelane

setup = Path(librelane.__file__).parent / "scripts" / "netgen" / "setup.tcl"
script = setup.read_text(encoding="utf-8")
needle = "source $::env(NETGEN_SETUP)\n"
if script.count(needle) != 1:
    raise RuntimeError(f"Expected a single PDK setup source in {setup}")
setup.write_text(
    script.replace(
        needle,
        """try {
    source $::env(NETGEN_SETUP)
} on error {message options} {
    puts stderr [dict get $options -errorinfo]
    return -options $options $message
}
""",
    ),
    encoding="utf-8",
)
