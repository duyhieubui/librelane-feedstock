# LibreLane conda packages

## Linux x86-64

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

## Windows x86-64

The [Windows dependency workflow](.github/workflows/windows-runtime.yml) checks the published tool binaries in fresh environments for Python 3.11–3.15. Once native OpenROAD packages are indexed, dispatch it with `full_flow` enabled to install the complete stack on all five Python versions and run the Sky130 flow on Python 3.15.

For end-to-end validation, run LibreLane with a manually selected Sky130 PDK. Fetch a specific revision with Ciel, then pass its version directory directly so no PDK activation symlinks are needed. From the activated LibreLane environment in PowerShell:

```powershell
$revision = '8afc8346a57fe1ab7934ba5a6056ea8b43078e71'
$pdkStore = Join-Path $env:USERPROFILE '.ciel'
ciel fetch --pdk-family sky130 --pdk-root $pdkStore $revision
$pdkVersion = Join-Path $pdkStore "ciel/sky130/versions/$revision"
$env:QT_QPA_PLATFORM = 'offscreen'
librelane --smoke-test --manual-pdk --pdk-root $pdkVersion -j 4
```

Install openEMS in a separate environment from LibreLane: openEMS 0.37.0 uses Boost 1.90, while this OpenROAD snapshot uses Boost 1.88.
