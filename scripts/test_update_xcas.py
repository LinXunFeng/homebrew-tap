import hashlib
import unittest
from unittest.mock import patch

from update_xcas import updated_formula


def formula(version, archive):
    digest = hashlib.sha256(archive).hexdigest()
    return (
        f'  url "https://github.com/LinXunFeng/xcas/releases/download/v{version}/xcas-macos.tar.gz"\n'
        f'  version "{version}"\n'
        f'  sha256 "{digest}"\n'
    )


@patch("update_xcas.download")
class UpdateTests(unittest.TestCase):
    current = formula("0.9.0", b"old")

    def test_upgrade_and_replay(self, download):
        expected = formula("0.10.0", b"new")
        base = "https://github.com/LinXunFeng/xcas/releases/download/v0.10.0"
        download.side_effect = {
            f"{base}/xcas-macos.tar.gz": b"new",
            f"{base}/xcas.rb": expected.encode(),
        }.__getitem__
        result = updated_formula(self.current, "0.10.0")
        self.assertEqual(result, expected)
        self.assertEqual(updated_formula(result, "0.10.0"), result)

    def test_remote_cache_bundle_migration(self, download):
        legacy = '    bin.install "xcas"\n  end\n\n  test do\n'
        bundle = (
            '    bin.install "xcas", "xcas-server", "xcas-proxy", "xcas.init.gradle"\n'
            '  end\n\n  test do\n'
            '    assert_predicate bin/"xcas-server", :executable?\n'
            '    assert_predicate bin/"xcas-proxy", :executable?\n'
            '    assert_predicate bin/"xcas.init.gradle", :file?\n'
        )
        current = formula("0.5.0", b"old") + legacy
        expected = formula("0.6.0", b"new") + bundle
        for version, source, archive, target in [
            ("0.5.0", current, b"old", current),
            ("0.6.0", current, b"new", expected),
            ("0.6.0", expected, b"new", expected),
            ("0.6.1", expected, b"next", formula("0.6.1", b"next") + bundle),
        ]:
            download.side_effect = [archive, target.encode()]
            self.assertEqual(updated_formula(source, version), target)

        for asset in (expected + "extra_code", expected.replace("xcas-proxy", "other"),
                      formula("0.6.0", b"wrong") + bundle, formula("0.6.0", b"new") + legacy):
            download.side_effect = [b"new", asset.encode()]
            with self.assertRaises(ValueError):
                updated_formula(current, "0.6.0")

        download.side_effect = [b"new", expected.encode()]
        with self.assertRaisesRegex(ValueError, "install block"):
            updated_formula(current + legacy, "0.6.0")

    def test_invalid_version_or_downgrade(self, download):
        for version in ("0.8.9", "0.10.0-beta", "1.02.3", "../1.0.0", "1.0.0\n"):
            with self.subTest(version=version), self.assertRaises(ValueError):
                updated_formula(self.current, version)
        download.assert_not_called()

    def test_changed_checksum_for_same_version(self, download):
        download.side_effect = [b"new", formula("0.9.0", b"new").encode()]
        with self.assertRaises(ValueError):
            updated_formula(self.current, "0.9.0")

    def test_untrusted_formula_or_archive(self, download):
        expected = formula("0.10.0", b"new")
        for asset in (expected + "extra_code", expected.replace("github.com", "example.org"),
                      formula("0.10.0", b"other")):
            download.side_effect = [b"new", asset.encode()]
            with self.subTest(asset=asset), self.assertRaises(ValueError):
                updated_formula(self.current, "0.10.0")

    def test_missing_checksum_in_both_files(self, download):
        download.side_effect = [b"new", formula("0.10.0", b"new").split("  sha256")[0].encode()]
        with self.assertRaises(ValueError):
            updated_formula(self.current.split("  sha256")[0], "0.10.0")
