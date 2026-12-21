# free signals: https://194-242-56-10.sslip.io/m/gh
# SPDX-License-Identifier: Apache-2.0
"""The ``thuztra-checks`` command from the ``thuztra-checks`` alias package.

It runs ``thuztra.cli.main``, the same command the ``thuztra`` package installs.
"""


def main() -> int:
    from thuztra.cli import main as run
    return run()
