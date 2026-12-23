"""JSON command line: python -m qsim_qpu metadata | python -m qsim_qpu simulate <circuit text>."""

from __future__ import annotations

import json
import sys

from .adapter import quantumlib_metadata, simulate


def main(argv: list[str]) -> int:
    if argv[:1] == ["metadata"]:
        result = quantumlib_metadata()
    elif argv[:1] == ["simulate"] and len(argv) == 2:
        try:
            result = simulate(argv[1])
        except ValueError as error:
            print(json.dumps({"error": str(error)}))
            return 2
    else:
        print(json.dumps({"error": "usage: metadata | simulate <circuit text>"}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
