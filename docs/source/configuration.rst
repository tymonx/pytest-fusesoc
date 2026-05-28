.. SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
.. SPDX-License-Identifier: Apache-2.0

Configuration
#############

The standard ``fusesoc.conf`` file is used to configure ``fusesoc``.
At least it should contain location (local or remote) to FuseSoC ``*.core`` files.
Example content of ``fusesoc.conf`` file:

.. code:: ini

   # fusesoc.conf
   [library.rtl]
   location = rtl

Plugin is expecting the ``fusesoc.conf`` file at the same directory level like ``pytest`` configuration file (``pyproject.toml``):

.. code:: shell

   .
   ├── pyproject.toml
   └── fusesoc.conf

If not present, ``fusesoc`` will try to find and pick configuration file from other expected locations.
Please refer to the official FuseSoC documentation for more details.

The ``fusesoc`` command line interface invoked by the ``pytest`` can be further configured by using:

* :py:class:`~pytest_fusesoc.FuseSoC` instance created by :py:fixture:`~pytest_fusesoc.plugin.fusesoc` fixture
* positional and named arguments of :py:deco:`pytest.mark.fusesoc` marker
* ``pytest`` plugin command line arguments ``--fusesoc-*``
* ``fusesoc_*`` options set in ``pytest`` configuration file like ``pyproject.toml``

List of available options of ``pytest-fusesoc`` plugin can be listed by invoking:

.. code:: shell

   pytest --help

Options
=======

.. argparse::
   :module: pytest_fusesoc.plugin
   :func: _options_for_documentation
   :prog: pytest
