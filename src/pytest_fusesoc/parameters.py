# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Handling FuseSoC parameter arguments."""

from typing import Any
from collections.abc import MutableMapping, Sequence

from argparse import ArgumentParser, Namespace, Action


class Parameters(Action):
    """Handling FuseSoC parameter argument."""

    def __call__(
        self,
        parser: ArgumentParser,
        namespace: Namespace,
        values: str | Sequence[Any] | None,
        option_string: str | None = None,
    ) -> None:
        if getattr(namespace, self.dest, None) is None:
            setattr(namespace, self.dest, {})

        parameters: MutableMapping[str, object] = getattr(namespace, self.dest)

        if isinstance(values, str):
            if "=" in values:
                name, _, value = values.partition("=")
                parameters[name] = value
            else:
                parameters[values] = True
