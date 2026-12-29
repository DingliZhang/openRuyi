# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

"""List the pbuild jobs for changed source directories in the PR checkout."""

import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def jobs(package):
    if not re.fullmatch(r"[\w.+-]+", package) or package in (".", ".."):
        raise ValueError(f"Invalid source package name: {package!r}")
    directory = Path("SPECS", package)
    if not directory.is_dir():
        return  # The PR deleted this source package.

    multibuild = directory / "_multibuild"
    if not multibuild.is_file():
        yield package
        return

    root = ET.parse(multibuild).getroot()
    if root.get("buildemptyflavor", "true") not in ("false", "0"):
        yield package
    # Keep the existing main-only policy for legacy <package> bootstrap and ROCm builds.
    for node in root.findall("flavor"):
        flavor = (node.text or "").strip()
        if not re.fullmatch(r"[\w.+-]+", flavor):
            raise ValueError(f"Invalid flavor in {multibuild}: {flavor!r}")
        yield f"{package}:{flavor}"


if __name__ == "__main__":
    changed = subprocess.check_output(
        ["git", "diff", "--no-renames", "--name-only", "-z", sys.argv[1], "HEAD", "--", "SPECS/"]
    )
    packages = {path.split("/")[1] for path in changed.decode().split("\0") if path.count("/") >= 2}
    for package in sorted(packages):
        for job in dict.fromkeys(jobs(package)):
            print(job)
