.. SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
.. SPDX-License-Identifier: Apache-2.0

Installation
############

To install plugin:

.. code:: shell

    pip install pytest-fusesoc

The recommended way is to add plugin to the `pyproject.toml`_ file as an optional dependency
with other dependencies that are used in testing:

.. code:: toml

    # pyproject.toml
    [project.optional-dependencies]
    test = [
        "pytest",
        "pytest-fusesoc",
        # ...
    ]

And install everything within Python virtual environment:

.. code:: shell

    uv venv
    . .venv/bin/activate
    uv pip install --editable .[test]


.. _pyproject.toml: https://packaging.python.org/en/latest/specifications/pyproject-toml/
