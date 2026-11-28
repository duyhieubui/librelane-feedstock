# LibreLane on Linux x86-64

Install LibreLane and its toolchain from the `duyhieu/label/conda-forge` and `conda-forge` channels:

```sh
conda create -n librelane --override-channels --strict-channel-priority \
    -c duyhieu/label/conda-forge -c conda-forge librelane python=3.15
conda activate librelane
librelane --version
```

The package uses conda-forge builds of KLayout, Magic, Netgen LVS, and Verilator. A separate `klayout-ruby` executable runs KLayout's Ruby-based signoff runsets. It comes from `duyhieu/label/conda-forge` alongside the Python-enabled Yosys build, OpenROAD (including `sta`), EQY, SymbiYosys, Bitwuzla, Ciel, yamlcore, and lln-libparse.

Process design kits (PDKs) are installed separately. With the appropriate PDK available, run `librelane --smoke-test` to exercise the complete flow.

When changing the recipe or CI settings, regenerate the workflow with `conda smithy rerender` and run `./build-locally.py linux_64_` from the feedstock root.
