# SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
# SPDX-License-Identifier: Apache-2.0

from datetime import datetime


extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.doctest",
    "sphinx.ext.todo",
    "sphinx.ext.coverage",
    "sphinx.ext.imgmath",
    "sphinx.ext.viewcode",
    "sphinx.ext.napoleon",
    "sphinx.ext.extlinks",
    "sphinx.ext.intersphinx",
    "sphinx.ext.inheritance_diagram",
    "sphinx_autofixture",
    "sphinx_argparse_cli",
    "sphinxarg.ext",
]

html_theme = "sphinx_book_theme"

master_doc = "index"

# General information about the project.
project = "pytest-fusesoc"
author = ""  # prevent printing extra "By {author}" above copyright line in HTML footer
years = f"2026-{datetime.now().year}"
copyright = (
    f"{datetime.now().year} Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>"
)
