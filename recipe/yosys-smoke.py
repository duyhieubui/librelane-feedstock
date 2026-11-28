from pathlib import Path

from pyosys import libyosys

Path("smoke.v").write_text("module smoke(input a, output b); assign b = ~a; endmodule\n")
design = libyosys.Design()
libyosys.run_pass("read_verilog smoke.v; synth -top smoke; check -assert", design)
