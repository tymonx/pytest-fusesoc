# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Pytest stash keys."""

from pytest import StashKey


MARKERS: StashKey[list[str]] = StashKey[list[str]]()
"""List of pytest markers."""

OPTIONS: StashKey[dict[str, object]] = StashKey[dict[str, object]]()
"""FuseSoC options."""
