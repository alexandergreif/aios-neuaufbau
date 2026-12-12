#!/usr/bin/env python3
"""Preview or confirm a single setup step or a local activation record."""

import package_operations


def main(argv=None):
    return package_operations.main("activate", argv)


if __name__ == "__main__":
    raise SystemExit(main())
