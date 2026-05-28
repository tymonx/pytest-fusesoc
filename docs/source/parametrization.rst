.. SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com>
.. SPDX-License-Identifier: Apache-2.0

Parametrization
###############

.. code:: python

   import pytest
   from pytest_fusesoc import FuseSoC

   @pytest.mark.fusesoc("vendor:library:name", target="sim")
   @pytest.mark.parametrize("width", (1, 2, 4, 8))
   def test_sim(fusesoc: FuseSoC, width: int) -> None:
       """Run simulation target of FuseSoC core."""
       # The WIDTH parameter that can be used by FuseSoC core target is defined in FuseSoC core itself
       fusesoc.run(WIDTH=width)
