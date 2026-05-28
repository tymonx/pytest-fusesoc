# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Pytest plugin to run simulation targets."""

from .fusesoc import FuseSoC

__all__ = ["FuseSoC"]
