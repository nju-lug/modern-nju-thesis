"""PDF metadata regression test (requires Typst and Poppler's pdfinfo).

Run: python3 tests/test_anonymous_metadata.py
Set TYPST to a specific compiler binary to test the minimum and current versions.
"""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
AUTHOR = "NJU_SYNTHETIC_AUTHOR_8124"
TITLE = "Synthetic metadata regression"
DC = "{http://purl.org/dc/elements/1.1/}"


class AnonymousMetadataTest(unittest.TestCase):
    def test_author_metadata(self):
        with tempfile.TemporaryDirectory() as directory:
            for doctype in ("bachelor", "master", "doctor"):
                for mode in ("default", "false", "true"):
                    with self.subTest(doctype=doctype, anonymous=mode):
                        pdf = Path(directory) / "fixture.pdf"
                        subprocess.run(
                            [
                                os.environ.get("TYPST", "typst"), "compile",
                                "--root", str(ROOT),
                                "--input", f"doctype={doctype}",
                                "--input", f"anonymous={mode}",
                                str(ROOT / "tests/anonymous-metadata.typ"),
                                str(pdf),
                            ],
                            check=True,
                            cwd=ROOT,
                        )
                        info = subprocess.check_output(
                            ["pdfinfo", str(pdf)], text=True
                        )
                        fields = dict(
                            (name, value.strip())
                            for line in info.splitlines()
                            if ":" in line
                            for name, value in [line.split(":", 1)]
                        )
                        xmp = subprocess.check_output(
                            ["pdfinfo", "-meta", str(pdf)], text=True
                        )
                        metadata = ET.fromstring(xmp)
                        creators = [
                            text.strip()
                            for creator in metadata.iter(DC + "creator")
                            for text in creator.itertext()
                            if text.strip()
                        ]
                        self.assertEqual(fields["Title"], TITLE)
                        if mode == "true":
                            self.assertFalse(fields.get("Author", ""))
                            self.assertEqual(creators, [])
                            self.assertNotIn(AUTHOR, xmp)
                        else:
                            self.assertEqual(fields.get("Author"), AUTHOR)
                            self.assertIn(AUTHOR, creators)


if __name__ == "__main__":
    unittest.main()
