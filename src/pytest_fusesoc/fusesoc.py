# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

"""Invoking fusesoc."""

import shlex
from typing import Any
from subprocess import run
from pathlib import Path
from collections.abc import MutableMapping, MutableSequence, Mapping, Sequence, Iterable
from pytest import Item

from .stash import OPTIONS


class FuseSoC:
    def __init__(
        self,
        item: Item | None = None,
        system: str | None = None,
        target: str | None = None,
    ) -> None:
        """Create new instance of FuseSoC to run target of FuseSoC core.

        Examples:

        .. code:: python

           import pytest
           from pytest_fusesoc import FuseSoC

           @pytest.mark.fusesoc("vendor:library:name", target="sim")
           def test_sim(fusesoc: FuseSoC) -> None:
               \"\"\"Run simulation target of FuseSoC core.\"\"\"
               fusesoc.run()

        Args:
            item: Pytest item associated with test.
            system: Name of FuseSoC core to run in form of VLN ``<vendor>:<library>:<name>``.
            target: Name of FuseSoC core target to run.
        """
        # fusesoc --help
        self.cores_roots: Sequence[Path | str] = []
        """Add additional directories containing cores."""

        self.config: Path | str | None = None
        """Specify the config file to use."""

        self.monochrome: bool = False
        """Don't use color for messages."""

        self.verbose: bool = False
        """More info messages."""

        self.log_file: Path | str | None = None
        """Write log messages to file."""

        self.ssh_trustfile: Path | str | None = None
        """Override trustfile in ``fusesoc.conf``."""

        # fusesoc run --help
        self.clean: bool = False
        """Clean build directory on start."""

        self.no_export: bool = False
        """Reference source files from their current location instead of exporting to a build tree."""

        self.build_root: Path | str | None = None
        """Output directory for build. VLNV will be appended (defaults to ``build/``)."""

        self.work_root: Path | str | None = None
        """Output directory for build. VLNV will not be appended (overrides build-root)."""

        self.filters: MutableSequence[str] = []
        """Add filter. Can be specified multiple times to add multiple filters."""

        self.setup: bool = False
        """Execute setup stage."""

        self.build: bool = False
        """Execute build stage."""

        self.target: str | None = target
        """Override default target."""

        self.tool: str | None = None
        """Override default tool for target."""

        self._flags: MutableMapping[str, object] = {}
        """Custom use flags."""

        self.resolve_env_vars_early: bool = False
        """Resolve environment variables in FuseSoC (defaults to no resolution)."""

        self.system_name: str | None = None
        """Override default ``VLNV`` name for system."""

        self.allow_additional_properties: bool = False
        """Allow additional properties in core files."""

        self.lockfile: Path | str | None = None
        """Lockfile file path."""

        self.mappings: MutableSequence[str] = []
        """The VLNV of a core's mapping to apply."""

        self.system: str | None = system
        """Select a system to operate on."""

        # fusesoc run <system> --help
        self.backendargs: MutableSequence[str] = []
        """Arguments to be sent to backend."""

        self.cwd: Path | str | None = None
        """Set working directory for fusesoc."""

        self._parameters: MutableMapping[str, object] = {}
        """Additional parameters."""

        if item:
            for name, value in item.config.stash[OPTIONS].items():
                if value:
                    self._set_attribute(name, value)

            for marker in reversed(list(item.iter_markers("fusesoc"))):
                if marker.args:
                    if marker.args[0].startswith("-"):
                        self.backendargs = list(marker.args)
                    else:
                        self.system = str(marker.args[0])

                        if len(marker.args) > 1:
                            self.backendargs = list(marker.args[1:])

                for name, value in marker.kwargs.items():
                    self._update_attribute(name, value)

            if not self.cwd:
                self.cwd = item.config.invocation_params.dir

            if not self.config and item.config.inipath:
                config: Path = item.config.inipath.parent / "fusesoc.conf"

                if config.is_file():
                    self.config = config

    @property
    def flags(self) -> MutableMapping[str, object]:
        """Custom use flags."""
        return self._flags

    @flags.setter
    def flags(self, flags: Sequence[str] | MutableMapping[str, object]) -> None:
        if isinstance(flags, Sequence):
            self._flags = {}

            for flag in flags:
                if flag.startswith("+"):
                    self._flags[flag[1:]] = True
                elif flag.startswith("-"):
                    self._flags[flag[1:]] = False
                else:
                    self._flags[flag] = True
        else:
            self._flags = flags

    @property
    def parameters(self) -> MutableMapping[str, object]:
        """Parameters passed to backend."""
        return self._parameters

    @parameters.setter
    def parameters(
        self, parameters: Sequence[str] | MutableMapping[str, object]
    ) -> None:
        if isinstance(parameters, Sequence):
            self._parameters = {}

            for parameter in parameters:
                if "=" in parameter:
                    name, _, value = parameter.partition("=")
                    self._parameters[name] = value
                else:
                    self._parameters[parameter] = True
        else:
            self._parameters = parameters

    def get(self, name: str, default: Any = None) -> Any:
        """Get parameter.

        Args:
            name: Name of parameter.
            default: Default value of parameter.

        Returns:
            Value of parameter.
        """
        return self.parameters.get(name, default)

    def run(self, *backendargs: str, **parameters: object) -> None:
        """Run target of FuseSoC core.

        Args:
            *backendargs: Additional arguments passed to Edalize backend.
            **parameters: Additional named parameters passed to Edalize backend.
        """
        __tracebackhide__ = True

        cmd: list[str] = ["fusesoc"]

        # fusesoc --help
        for cores_root in self.cores_roots:
            cmd.extend(("--cores-root", str(cores_root)))

        if self.config:
            cmd.extend(("--config", str(self.config)))

        if self.monochrome:
            cmd.append("--monochrome")

        if self.verbose:
            cmd.append("--verbose")

        if self.log_file:
            cmd.extend(("--log-file", str(self.log_file)))

        if self.ssh_trustfile:
            cmd.extend(("--ssh-trustfile", str(self.ssh_trustfile)))

        cmd.append("run")

        # fusesoc run --help
        if self.clean:
            cmd.append("--clean")

        if self.no_export:
            cmd.append("--no-export")

        if self.build_root:
            cmd.extend(("--build-root", str(self.build_root)))

        if self.work_root:
            cmd.extend(("--work-root", str(self.work_root)))

        for name in self.filters:
            cmd.extend(("--filter", name))

        if self.setup:
            cmd.append("--setup")

        if self.build:
            cmd.append("--build")

        if self.target:
            cmd.extend(("--target", self.target))

        if self.tool:
            cmd.extend(("--tool", self.tool))

        for name, value in self.flags.items():
            if value is True:
                cmd.extend(("--flag", name))
            elif value is False or value is None:
                cmd.extend(("--flag", f"-{name}"))
            else:
                cmd.extend(("--flag", f"{name}_{value}"))

        if self.resolve_env_vars_early:
            cmd.append("--resolve-env-vars-early")

        if self.allow_additional_properties:
            cmd.append("--allow-additional-properties")

        if self.lockfile:
            cmd.extend(("--lockfile", str(self.lockfile)))

        for mapping in self.mappings:
            cmd.extend(("--mapping", mapping))

        if self.system:
            cmd.append(self.system)
        else:
            raise RuntimeError("System of FuseSoC core was not selected")

        # fusesoc run <name> --help
        cmd.extend(self.backendargs)
        cmd.extend(backendargs)

        self._add_parameters(cmd, self.parameters)
        self._add_parameters(cmd, parameters)

        run(cmd, check=True, cwd=self.cwd)

    def _add_parameters(self, cmd: list[str], parameters: Mapping[str, object]) -> None:
        """Add parameters to list of arguments.

        Args:
            cmd: List of fusesoc arguments.
            parameters: Parameters to add to list of fusesoc arguments.
        """
        for name, value in parameters.items():
            if value is False or value is None:
                pass
            elif value is True:
                cmd.append(f"--{name}")
            elif isinstance(value, str):
                cmd.extend((f"--{name}", value))
            elif isinstance(value, Iterable):
                cmd.extend((f"--{name}", shlex.join(value)))
            else:
                cmd.extend((f"--{name}", str(value)))

    def _update_attribute(self, name: str, value: object) -> None:
        """Update attribute.

        Args:
            name: Name of attribute.
            value: Value of attribute.
        """
        if hasattr(self, name):
            if name.endswith("_append"):
                self._append_attribute(name.removesuffix("_append"), value)
            else:
                self._set_attribute(name, value)
        else:
            self.parameters[name] = value

    def _set_attribute(self, name: str, value: object) -> None:
        """Set attribute.

        Args:
            name: Name of attribute.
            value: Value of attribute.
        """
        if not isinstance(value, str) and isinstance(value, (list, dict, set)):
            setattr(self, name, value.copy())
        else:
            setattr(self, name, value)

    def _append_attribute(self, name: str, value: object) -> None:
        """Append attribute.

        Args:
            name: Name of attribute.
            value: Value of attribute.
        """
        if isinstance(value, Mapping):
            getattr(self, name).update(value)
        elif not isinstance(value, str) and isinstance(value, Iterable):
            getattr(self, name).extend(value)
        else:
            setattr(self, name, value)

    def __setitem__(self, name: str, value: object) -> None:
        """Set parameter.

        Args:
            name: Name of parameter.
            value: Value of parameter to set.
        """
        self.parameters[name] = value

    def __getitem__(self, name: str) -> Any:
        """Get parameter.

        Args:
            name: Name of parameter.

        Returns:
            Value of parameter.
        """
        return self.parameters[name]
