#!/usr/bin/env python3
"""Preview or install a confirmed local profile."""


def main(argv=None):
    import package_operations
    return package_operations.main("install", argv)


if __name__ == "__main__":
    raise SystemExit(main())
