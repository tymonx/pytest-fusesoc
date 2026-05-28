# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

import cocotb


@cocotb.test
async def simple_dut(dut) -> None:
    raise RuntimeError("x")
    pass
