"""Allow `python -m kdp_keywords`."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
