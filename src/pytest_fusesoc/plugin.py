# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Pytest plugin to run FuseSoC simulation targets."""

import shlex
from pathlib import Path
from typing import Any, Literal
from collections.abc import Mapping
from subprocess import run
from argparse import ArgumentParser

from pytest import (
    Session,
    Config,
    Parser,
    PytestPluginManager,
    FixtureRequest,
    Collector,
    fixture,
)

from .parameters import Parameters
from .fusesoc import FuseSoC
from .flags import Flags
from .stash import MARKERS, OPTIONS
from .tools import TOOLS
from .file import File


@fixture
def fusesoc(request: FixtureRequest) -> FuseSoC:
    """Return a :class:`~pytest_fusesoc.FuseSoC` instance to run target of FuseSoC core.

    Examples:

    .. code:: python

       import pytest
       from pytest_fusesoc import FuseSoC

       @pytest.mark.fusesoc("vendor:library:name", target="sim")
       def test_sim(fusesoc: FuseSoC) -> None:
           \"\"\"Run simulation target of FuseSoC core.\"\"\"
           fusesoc.run()
    """
    return FuseSoC(request.function)


def pytest_addoption(parser: Parser, pluginmanager: PytestPluginManager) -> None:
    """Add FuseSoC command line arguments to pytest.

    Args:
        parser: The Pytest parser object.
        pluginmanager: The Pytest plugin manager object.
    """
    group = parser.getgroup("fusesoc", description="FuseSoC options")

    group.addoption(
        "--fusesoc-cwd",
        metavar="PATH",
        type=Path,
        help="Working directory for fusesoc",
    )

    # fusesoc --help
    group.addoption(
        "--fusesoc-cores-root",
        dest="fusesoc_cores_roots",
        metavar="PATH",
        action="append",
        default=[],
        type=Path,
        help="Add additional directories containing cores",
    )

    group.addoption(
        "--fusesoc-config",
        metavar="FILE",
        type=Path,
        help="Specify the config file to use",
    )

    group.addoption(
        "--fusesoc-monochrome",
        action="store_true",
        help="Don't use color for messages",
    )

    group.addoption(
        "--fusesoc-verbose",
        action="store_true",
        help="More info messages",
    )

    group.addoption(
        "--fusesoc-log-file",
        metavar="FILE",
        type=Path,
        help="Write log messages to file",
    )

    group.addoption(
        "--fusesoc-ssh-trustfile",
        metavar="FILE",
        type=Path,
        help="Override trustfile in fusesoc.conf",
    )

    # fusesoc run --help
    group.addoption(
        "--fusesoc-clean",
        action="store_true",
        help="Clean build directory on start",
    )

    group.addoption(
        "--fusesoc-no-export",
        action="store_true",
        help="Reference source files from their current location instead of exporting to a build tree",
    )

    group.addoption(
        "--fusesoc-build-root",
        metavar="PATH",
        type=Path,
        help="Output directory for build. VLNV will be appended (defaults to build/)",
    )

    group.addoption(
        "--fusesoc-work-root",
        metavar="PATH",
        type=Path,
        help="Output directory for build. VLNV will not be appended (overrides build-root)",
    )

    group.addoption(
        "--fusesoc-filter",
        dest="fusesoc_filters",
        metavar="FILTER",
        action="append",
        default=[],
        help="Add filter. Can be specified multiple times to add multiple filters",
    )

    group.addoption(
        "--fusesoc-setup",
        action="store_true",
        help="Execute setup stage",
    )

    group.addoption(
        "--fusesoc-build",
        action="store_true",
        help="Execute build stage",
    )

    group.addoption(
        "--fusesoc-target",
        metavar="TARGET",
        help="Override default target",
    )

    group.addoption(
        "--fusesoc-tool",
        metavar="TOOL",
        help="Override default tool for target",
    )

    group.addoption(
        "--fusesoc-flag",
        dest="fusesoc_flags",
        metavar="FLAG",
        default={},
        action=Flags,
        help="Set custom use flags. Can be specified multiple times",
    )

    group.addoption(
        "--fusesoc-resolve-env-vars-early",
        action="store_true",
        help="Resolve environment variables in FuseSoC (defaults to no resolution)",
    )

    group.addoption(
        "--fusesoc-system-name",
        metavar="NAME",
        help="Override default VLNV name for system",
    )

    group.addoption(
        "--fusesoc-allow-additional-properties",
        action="store_true",
        help="Allow additional properties in core files",
    )

    group.addoption(
        "--fusesoc-lockfile",
        metavar="FILE",
        type=Path,
        help="Lockfile file path",
    )

    group.addoption(
        "--fusesoc-mapping",
        dest="fusesoc_mappings",
        metavar="MAPPING",
        action="append",
        default=[],
        help="The VLNV of a core's mapping to apply",
    )

    group.addoption(
        "--fusesoc-system",
        metavar="SYSTEM",
        help="Select a system to operate on",
    )

    group.addoption(
        "--fusesoc-backendargs",
        metavar="ARGS",
        action="extend",
        type=shlex.split,
        default=[],
        help="Arguments to be sent to backend",
    )

    group.addoption(
        "--fusesoc-parameter",
        dest="fusesoc_parameters",
        metavar="NAME[=VALUE]",
        action=Parameters,
        default={},
        help="Parameter to set",
    )

    for option in group.options:
        attrs: Mapping[str, Any] = option.attrs()
        ini_type: Literal["string", "bool", "paths", "args"] = "string"
        action: str | None = attrs.get("action")

        if action == "store_true":
            ini_type = "bool"
        elif action in ("append", "extend", Flags, Parameters):
            ini_type = "paths" if attrs.get("type") is Path else "args"

        parser.addini(
            option.dest,
            help=attrs["help"],
            type=ini_type,
        )


def _options_for_documentation() -> ArgumentParser:
    parser: Parser = Parser()

    pytest_addoption(parser, PytestPluginManager())

    return parser.optparser


def pytest_configure(config: Config) -> None:
    """Configure pytest plugin.

    Args:
        config: The Pytest configuration object.
    """
    config.addinivalue_line(
        "markers",
        "fusesoc(system, *backendargs, **parameters): mark test to run with FuseSoC",
    )

    for tool, description in TOOLS.items():
        config.addinivalue_line(
            "markers",
            f"{tool}: mark test to run with {description}",
        )


def pytest_sessionstart(session: Session) -> None:
    """Pytest session.

    Args:
        session: The Pytest session object.
    """
    # Get all defined pytest markers
    session.config.stash[MARKERS] = [
        marker.partition(":")[0].partition("(")[0].strip()
        for marker in session.config.getini("markers")
    ]

    session.config.stash[OPTIONS] = {
        name.removeprefix("fusesoc_"): value
        for name, value in vars(session.config.option).items()
        if name.startswith("fusesoc_")
    }

    config: Path | str | None = session.config.option.fusesoc_config

    if not config and session.config.inipath:
        config = session.config.inipath.parent / "fusesoc.conf"

    cmd: list[str] = ["fusesoc"]

    if config and Path(config).is_file():
        cmd.extend(("--config", str(config)))

    cmd.extend(("library", "list"))

    run(cmd)


def pytest_collect_file(file_path: Path, parent: Collector) -> Collector | None:
    """Collect FuseSoC ``*.core`` file."""
    if file_path.suffix == ".core":
        return File.from_parent(parent, path=file_path)

    return None
