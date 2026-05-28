<!-- SPDX-FileCopyrightText: 2026 Tymoteusz Blazejczyk <tymoteusz.blazejczyk@tymonx.com> -->
<!-- SPDX-License-Identifier: Apache-2.0 -->

# pytest-fusesoc

[Pytest][] plugin to run simulation targets of [FuseSoc][] core.

## Testing

Create Python virtual environment:

```plaintext
uv venv 
```

Activate created Python virtual environment:

```plaintext
. .venv/bin/activate
```

Install project in editable mode with `dev` dependencies:

```plaintext
uv pip install --editable .[dev]
```

Run tests:

```plaintext
pytest -s -v
```

[Pytest]: https://docs.pytest.org
[FuseSoC]: https://fusesoc.readthedocs.io
