# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Definition of a single target in FuseSoC core that will be run by pytest."""

from typing import Any

from pytest import Item

from .fusesoc import FuseSoC
from .stash import MARKERS


class Target(Item):
    """FuseSoC core target to run."""

    def __init__(
        self,
        *args: Any,
        system: str,
        tool: str | None = None,
        flags: dict[str, object] | None = None,
        description: str | None = None,
        **kwargs: Any,
    ) -> None:
        """Create new instance of FuseSoC core target."""
        super().__init__(*args, **kwargs)

        self.obj = lambda: None

        if description:
            self.obj.__doc__ = description

        self.fusesoc: FuseSoC = FuseSoC(item=self, system=system, target=self.name)

        # Used when filtering tests with pytest -m '<marker>'
        markers: list[str] = self.config.stash[MARKERS]

        self.add_marker("fusesoc")

        if tool in markers:
            self.add_marker(tool)

        if flags:
            for key, value in flags.items():
                if value is False or value is None:
                    continue

                flag: str = key if value is True else f"{key}_{value}"

                if flag in markers:
                    self.add_marker(flag)

        for keyword in system.split(":"):
            self.extra_keyword_matches.add(keyword)

        self.extra_keyword_matches.add(system.rpartition(":")[0])
        self.extra_keyword_matches.add(system)

    def runtest(self) -> None:
        """Run FuseSoC core target."""
        __tracebackhide__ = True

        self.fusesoc.run()
