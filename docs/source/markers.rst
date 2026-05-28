.. SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
.. SPDX-License-Identifier: Apache-2.0

Markers Reference
#################

List of available markers of ``pytest-fusesoc`` plugin can be listed by invoking:

.. code:: shell

   pytest --markers

.. py:decorator:: pytest.mark.fusesoc(system: str, *backendargs: str, **parameters: object)

   Mark test to run with FuseSoC.

   Marker arguments are used to set attributes in :py:class:`~pytest_fusesoc.FuseSoC` instance created by :py:deco:`pytest.mark.fusesoc` marker.

   Examples:

   .. code:: python

      import pytest
      from pytest_fusesoc import FuseSoC

      @pytest.mark.fusesoc("vendor:library:name", target="sim")
      def test_sim(fusesoc: FuseSoC) -> None:
          """Run simulation target of FuseSoC core."""
          fusesoc.run()

   Args:
     system (str): Name of FuseSoC core to run in form of VLN ``<vendor>:<library>:<name>``.

     \*backendargs (str): Positional arguments passed to Edalize tool/flow backend.

     \*\*parameters (object): Named arguments used to configure :py:class:`~pytest_fusesoc.FuseSoC` instance created by :py:deco:`pytest.mark.fusesoc` marker.
