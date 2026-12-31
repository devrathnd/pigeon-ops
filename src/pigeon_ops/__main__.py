"""Allow `python -m pigeon_ops`."""

from __future__ import annotations

import sys

from pigeon_ops.cli import main

if __name__ == "__main__":
    sys.exit(main())
