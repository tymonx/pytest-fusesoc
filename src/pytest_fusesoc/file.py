# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Representation of FuseSoC core file."""

from typing import Any
from collections.abc import Iterable

from pytest import Item, Collector, File as PytestFile
from yaml import load

try:
    from yaml import CLoader as Loader
except ImportError:
    from yaml import Loader  # type: ignore

from .target import Target
from .tools import TOOLS


class File(PytestFile):
    """Collector to collect all simulation targets defined in FuseSoC ``*.core`` file."""

    def collect(self) -> Iterable[Item | Collector]:
        """Collect all simulation targets from FuseSoC ``*.core`` file."""
        self.obj = lambda: None

        with self.path.open("r") as file:
            core: dict[str, Any] = load(file, Loader=Loader)

        description: str | None = core.get("description")

        if description:
            self.obj.__doc__ = description

        system: str | None = core.get("name")

        if not system:
            return []

        targets: list[Target] = []

        for name, item in core.get("targets", {}).items():
            if not name or name[0] == ".":
                continue

            description = item.get("description")
            flow: str | None = item.get("flow")
            tool: str | None

            if flow:
                flow_options: dict[str, Any] | None = item.get("flow_options")
                tool = flow_options.get("tool") if flow_options else None
            else:
                tool = item.get("default_tool")

            if flow == "sim" or tool in TOOLS:
                flags: dict[str, object] | None = item.get("flags")

                target: Target = Target.from_parent(
                    self,
                    name=name,
                    system=system,
                    tool=tool,
                    flags=flags,
                    description=description,
                )

                targets.append(target)

        return targets
