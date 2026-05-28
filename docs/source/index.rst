.. SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
.. SPDX-License-Identifier: Apache-2.0

################################
Welcome to pytest-fusesoc plugin
################################

Why pytest-fusesoc plugin?
==========================

The ``pytest-fusesoc`` plugin allows to use `pytest`_ to discover and run simulation targets defined in `FuseSoC`_ ``*.core`` files.
Furthermore, test capabilities can be greatly increased with existing `pytest plugins`_, `pytest`_ built-in
features like `fixtures`_, test parametrization `@pytest.mark.parametrize`_, tests reporting and more.

.. toctree::
   :maxdepth: 1
   :caption: User Guides
   :name: user_guides
   :hidden:

   installation
   configuration
   parametrization

.. toctree::
   :maxdepth: 1
   :caption: Reference Guides
   :name: reference_guides
   :hidden:

   api
   markers
   fixtures

.. _FuseSoC: https://fusesoc.readthedocs.io/en/stable/
.. _pytest: https://docs.pytest.org/en/stable/
.. _pytest plugins: https://docs.pytest.org/en/stable/reference/plugin_list.html
.. _fixtures: https://docs.pytest.org/en/stable/explanation/fixtures.html
.. _@pytest.mark.parametrize: https://docs.pytest.org/en/stable/how-to/parametrize.html#pytest-mark-parametrize-parametrizing-test-functions
