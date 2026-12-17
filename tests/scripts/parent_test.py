"""Self-test of the scripts-depth job (ci.yml): with fetch-depth 2 the checkout is shallow, holds the
commit before HEAD and not the one before that. Exits 1 otherwise. For CI: in a full local clone it
fails."""

import subprocess
import sys


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)


def main() -> int:
    shallow = git("rev-parse", "--is-shallow-repository")
    if shallow.stdout.strip() != "true":
        print(f"expected a shallow checkout; git said: {shallow.stdout}{shallow.stderr}", file=sys.stderr)
        return 1
    if git("rev-parse", "-q", "--verify", "HEAD^1^{commit}").returncode != 0:
        print("fetch-depth 2 did not check out HEAD^1", file=sys.stderr)
        return 1
    if git("rev-parse", "-q", "--verify", "HEAD^1^1^{commit}").returncode == 0:
        print("fetch-depth 2 checked out the commit before HEAD^1 too", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
