"""Fixture for the scripts.yml self-test; also its self-test script, which checks that listed
self-tests run under the requested python-version and that the default fetch-depth (1) gives a
shallow checkout with no parent commit, and exits 1 otherwise. For CI: in a full local clone the
second check fails."""

import subprocess
import sys


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True)


def main() -> int:
    if sys.version_info[:2] != (3, 13):
        print(
            f"expected Python 3.13 (ci.yml scripts job python-version), got {sys.version.split()[0]}",
            file=sys.stderr,
        )
        return 1
    head, shallow = git("rev-parse", "--verify", "HEAD^{commit}"), git("rev-parse", "--is-shallow-repository")
    if head.returncode != 0 or shallow.stdout.strip() != "true":
        print(f"expected a shallow checkout with a HEAD commit; git said: {head.stderr}{shallow.stdout}{shallow.stderr}", file=sys.stderr)
        return 1
    if git("rev-parse", "-q", "--verify", "HEAD^1^{commit}").returncode == 0:
        print("fetch-depth 1 (the default) checked out HEAD^1", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
