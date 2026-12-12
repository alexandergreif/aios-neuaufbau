#!/usr/bin/env python3
"""Preview or recover a local AIOS package after confirmation."""

import package_operations


def main(argv=None):
    return package_operations.main("recover", argv)


if __name__ == "__main__":
    raise SystemExit(main())
