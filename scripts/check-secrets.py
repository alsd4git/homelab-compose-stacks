"""Scan exactly the files in the Git index, including on clean CI checkouts."""

import os
import subprocess
from tempfile import TemporaryDirectory


ignored = subprocess.check_output(
    ["git", "ls-files", "--cached", "--ignored", "--exclude-from=.gitignore", "-z"]
)
if ignored:
    raise SystemExit(
        "The index contains files excluded by .gitignore. "
        "Review them with git ls-files -ci --exclude-from=.gitignore."
    )

with TemporaryDirectory() as snapshot:
    subprocess.run(
        ["git", "checkout-index", "--all", f"--prefix={snapshot}{os.sep}"],
        check=True,
    )
    result = subprocess.run(["gitleaks", "dir", "--redact", "--no-banner", snapshot])
    raise SystemExit(result.returncode)
