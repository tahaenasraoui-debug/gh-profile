from __future__ import annotations

import argparse
import re
import sys

from gh_profile import __version__
from gh_profile.app import GitHubProfileApp

_VALID_USERNAME_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="gh-profile",
        description="Display a GitHub user's profile in a multi-pane terminal UI.",
    )
    parser.add_argument("username", help="GitHub username (e.g., torvalds, willmcgugan)")
    parser.add_argument(
        "-V",
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    args = parser.parse_args(argv)

    username = args.username.lstrip("@").strip()
    if not username or not _VALID_USERNAME_RE.fullmatch(username):
        print(
            "Error: Please provide a valid GitHub username "
            "(alphanumeric and hyphens, up to 39 chars).",
            file=sys.stderr,
        )
        sys.exit(1)

    app = GitHubProfileApp(username=username)
    app.run()


if __name__ == "__main__":
    main()
