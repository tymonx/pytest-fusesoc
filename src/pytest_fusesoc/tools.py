# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""List of tools. Used to create pytest markers and when detecting usage of FuseSoC Tool API."""

TOOLS: dict[str, str] = {
    "verilator": "Verilator simulator",
    "icarus": "Icarus simulator",
    "nvc": "NVC simulator",
    "ghdl": "GHDL simulator",
    "vunit": "VUnit framework",
    "xsim": "AMD/Xilinx Vivado Xsim logic simulator",
    "rivierapro": "Aldec Riviera Pro simulator",
    "modelsim": "Siemens ModelSim simulator",
    "xcelium": "Cadence Xcelium logic simulator",
    "vcs": "Synopsys VCS simulator",  # codespell:ignore
    "isim": "Cadence Isim simulator",
}
