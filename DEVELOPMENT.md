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

The [Windows dependency workflow](.github/workflows/windows-runtime.yml) checks the published tool binaries in fresh environments for Python 3.11–3.15. Dispatch it with `full_flow` enabled to test the complete stack on all five Python versions and run the `spm` RTL-to-GDSII smoke test on Python 3.15 for `sky130A`, `gf180mcuD`, and `ihp-sg13g2`. Each PDK job verifies nonempty GDSII and SPICE files, zero Magic DRC and Netgen LVS errors, and zero layout XOR differences, and uploads its outputs and logs separately. The Sky130 and IHP jobs also require zero KLayout DRC errors; LibreLane does not configure KLayout DRC for the pinned GF180 revision.

For local validation with LibreLane 3.0.17 build 19 or newer, run this from an activated conda environment in PowerShell:

```powershell
librelane --smoke-test --pdk sky130A
```

LibreLane fetches the pinned PDK into `%USERPROFILE%\.ciel` on first use and reuses the local files thereafter. It does not need Ciel activation symlinks, and supplies the conda Verilator resource path when the activation hook has not set it. Use `--pdk gf180mcuD` or `--pdk ihp-sg13g2` to select another PDK.

For a custom or separately installed PDK, fetch the chosen revision and pass its version directory directly with `--manual-pdk`. For example:

```powershell
$pdk = 'gf180mcuD'
$family = 'gf180mcu'
$revision = '54435919abffb937387ec956209f9cf5fd2dfbee'
$pdkStore = Join-Path $env:USERPROFILE '.ciel'
ciel fetch --pdk-family $family --pdk-root $pdkStore $revision
$pdkVersion = Join-Path $pdkStore "ciel/$family/versions/$revision"
$env:QT_QPA_PLATFORM = 'offscreen'
librelane --pdk $pdk --smoke-test --manual-pdk --pdk-root $pdkVersion -j 4
```

Install openEMS in a separate environment from LibreLane: openEMS 0.37.0 uses Boost 1.90, while this OpenROAD snapshot uses Boost 1.88.
