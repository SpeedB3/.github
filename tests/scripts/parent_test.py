"""Self-test of the scripts-depth job (ci.yml): with fetch-depth 2 the commit before HEAD is checked
out. Exits 1 otherwise."""

import subprocess
import sys


def main() -> int:
    parent = subprocess.run(["git", "rev-parse", "-q", "--verify", "HEAD^1^{commit}"], capture_output=True)
    if parent.returncode != 0:
        print("fetch-depth 2 did not check out HEAD^1", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
