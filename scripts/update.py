#!/usr/bin/env python3
"""Preview or update a local AIOS package after confirmation."""

import package_operations


def main(argv=None):
    return package_operations.main("update", argv)


if __name__ == "__main__":
    raise SystemExit(main())
