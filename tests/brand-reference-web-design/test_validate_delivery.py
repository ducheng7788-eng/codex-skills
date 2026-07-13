import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "skills" / "brand-reference-web-design" / "scripts" / "validate-delivery.py"


class ValidateDeliveryTests(unittest.TestCase):
    def run_validator(self, directory: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(directory)],
            text=True,
            capture_output=True,
            check=False,
        )

    def test_rejects_missing_output_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            result = self.run_validator(Path(temp_dir) / "missing")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("output directory does not exist", result.stdout.lower())

    def test_rejects_directory_without_index_html(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            result = self.run_validator(Path(temp_dir))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("index.html is missing", result.stdout.lower())

    def test_rejects_html_without_viewport_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "index.html").write_text(
                "<!doctype html><html><body><h1>Brand</h1></body></html>",
                encoding="utf-8",
            )
            result = self.run_validator(Path(temp_dir))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("viewport meta tag is missing", result.stdout.lower())

    def test_rejects_html_without_heading(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "index.html").write_text(
                '<!doctype html><html><head><meta name="viewport" content="width=device-width"></head><body><p>Brand</p></body></html>',
                encoding="utf-8",
            )
            result = self.run_validator(Path(temp_dir))

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("heading is missing", result.stdout.lower())

    def test_accepts_minimal_valid_delivery(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "index.html").write_text(
                '<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1"></head><body><h1>Brand</h1></body></html>',
                encoding="utf-8",
            )
            result = self.run_validator(Path(temp_dir))

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("delivery structure is valid", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
