# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Handling FuseSoC flag arguments."""

from typing import Any
from collections.abc import MutableMapping, Sequence

from argparse import ArgumentParser, Namespace, Action


class Flags(Action):
    """Handling FuseSoC flag argument."""

    def __call__(
        self,
        parser: ArgumentParser,
        namespace: Namespace,
        values: str | Sequence[Any] | None,
        option_string: str | None = None,
    ) -> None:
        if getattr(namespace, self.dest, None) is None:
            setattr(namespace, self.dest, {})

        flags: MutableMapping[str, object] = getattr(namespace, self.dest)

        if isinstance(values, str):
            if values.startswith("+"):
                flags[values[1:]] = True

            elif values.startswith("-"):
                flags[values[1:]] = False

            else:
                flags[values] = True
