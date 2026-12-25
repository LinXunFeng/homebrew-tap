"""Verify each release against the trusted xcas formula before updating it."""

import hashlib
from pathlib import Path
import re
import sys
from urllib.request import urlopen


def version_key(value):
    if not re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", value):
        raise ValueError("Expected MAJOR.MINOR.PATCH")
    return tuple(map(int, value.split(".")))


def download(url):
    with urlopen(url, timeout=30) as response:
        return response.read()


def updated_formula(current, version):
    target = version_key(version)
    releases = "https://github.com/LinXunFeng/xcas/releases/download"
    metadata = re.search(
        rf'^  url "{re.escape(releases)}/v([0-9.]+)/xcas-macos\.tar\.gz"\n'
        r'  version "\1"\n'
        r'  sha256 "[0-9a-f]{64}"$',
        current,
        re.MULTILINE,
    )
    if not metadata:
        raise ValueError("Expected a versioned xcas URL, matching version and SHA-256")
    old = metadata[1]
    if target < version_key(old):
        raise ValueError("Refusing to downgrade xcas")

    base = f"{releases}/v{version}"
    url = f"{base}/xcas-macos.tar.gz"
    digest = hashlib.sha256(download(url)).hexdigest()
    formula = current.replace(metadata[0], f'  url "{url}"\n  version "{version}"\n  sha256 "{digest}"')
    # Keep the CLI-only formula usable until the first bundled archive is published.
    if old == "0.5.0" and version == "0.6.0":
        legacy = '    bin.install "xcas"\n  end\n\n  test do\n'
        if formula.count(legacy) != 1:
            raise ValueError("Unexpected pre-bundle install block")
        formula = formula.replace(
            legacy,
            '    bin.install "xcas", "xcas-server", "xcas-proxy", "xcas.init.gradle"\n'
            '  end\n\n  test do\n'
            '    assert_predicate bin/"xcas-server", :executable?\n'
            '    assert_predicate bin/"xcas-proxy", :executable?\n'
            '    assert_predicate bin/"xcas.init.gradle", :file?\n',
        )
    if formula.encode() != download(f"{base}/xcas.rb"):
        raise ValueError("Unexpected release formula or archive checksum")
    if version == old and formula != current:
        raise ValueError("Refusing to replace a published checksum")
    return formula


if __name__ == "__main__":
    path = Path("Formula/xcas.rb")
    current = path.read_text()
    result = updated_formula(current, sys.argv[1])
    if result != current:
        path.write_text(result)
