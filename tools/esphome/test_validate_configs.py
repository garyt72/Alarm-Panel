import contextlib
import importlib.metadata
import io
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

import validate_configs


class ValidateConfigsTests(unittest.TestCase):
    def test_accepts_installed_versions_and_checks_both_configs(self):
        for version in ("2026.10.0", "2027.1.0"):
            with self.subTest(version=version):
                result = subprocess.CompletedProcess(args=[], returncode=0, stdout="", stderr="")
                with (
                    patch.object(validate_configs.importlib.metadata, "version", return_value=version),
                    patch.object(Path, "is_file", return_value=True),
                    patch.object(validate_configs.subprocess, "run", return_value=result) as run,
                    contextlib.redirect_stdout(io.StringIO()) as output,
                ):
                    self.assertEqual(validate_configs.main(), 0)
                self.assertIn(f"Using ESPHome {version}", output.getvalue())
                self.assertEqual(run.call_count, 2)

    def test_missing_esphome_reports_installation_error(self):
        with (
            patch.object(
                validate_configs.importlib.metadata,
                "version",
                side_effect=importlib.metadata.PackageNotFoundError,
            ),
            contextlib.redirect_stderr(io.StringIO()) as output,
        ):
            self.assertEqual(validate_configs.main(), 2)
        self.assertIn("ESPHome is not installed", output.getvalue())

    def test_failed_config_does_not_prevent_checking_other_config(self):
        results = [
            subprocess.CompletedProcess(args=[], returncode=1, stdout="password: hidden", stderr=""),
            subprocess.CompletedProcess(args=[], returncode=0, stdout="", stderr=""),
        ]
        with (
            patch.object(validate_configs.importlib.metadata, "version", return_value="2027.1.0"),
            patch.object(Path, "is_file", return_value=True),
            patch.object(validate_configs.subprocess, "run", side_effect=results) as run,
            contextlib.redirect_stdout(io.StringIO()) as output,
            contextlib.redirect_stderr(io.StringIO()) as errors,
        ):
            self.assertEqual(validate_configs.main(), 1)
        self.assertEqual(run.call_count, 2)
        self.assertIn("password: [REDACTED]", output.getvalue())
        self.assertIn("PASS esphome/alarm-panel-v2.yaml", output.getvalue())
        self.assertIn("alarm-panel-oled.yaml", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
