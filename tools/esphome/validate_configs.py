import importlib.metadata
import os
from pathlib import Path
import re
import subprocess
import sys


def redact(line: str) -> str:
    sensitive_field = re.compile(
        r"(?i)(\b(?:password|secret|encryption_key|api[_ -]?key|token|alarm[_ -]?code(?:[_ -][a-z0-9]+)?)\b\s*:\s*).*$"
    )
    return sensitive_field.sub(r"\1[REDACTED]", line)


def main() -> int:
    repository_root = Path(__file__).resolve().parents[2]
    try:
        installed_version = importlib.metadata.version("esphome")
    except importlib.metadata.PackageNotFoundError:
        print(
            "ESPHome is not installed in this Python environment. "
            "Install the validation requirements before running this command.",
            file=sys.stderr,
        )
        return 2

    executable_name = "esphome.exe" if os.name == "nt" else "esphome"
    esphome_cli = Path(sys.executable).parent / executable_name
    if not esphome_cli.is_file():
        print(f"ESPHome CLI not found in the active environment: {esphome_cli}", file=sys.stderr)
        return 2

    print(f"Using ESPHome {installed_version}")
    configs = (
        Path("esphome") / "alarm-panel-oled.yaml",
        Path("esphome") / "alarm-panel-v2.yaml",
    )
    failures = []

    for relative_path in configs:
        config_path = repository_root / relative_path
        print(f"Validating {relative_path.as_posix()}")
        if not config_path.is_file():
            print(f"FAIL {relative_path.as_posix()}: file not found")
            failures.append(relative_path)
            continue

        result = subprocess.run(
            [str(esphome_cli), "config", str(config_path)],
            cwd=repository_root,
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            print(f"PASS {relative_path.as_posix()}")
            continue

        print(f"FAIL {relative_path.as_posix()} (exit {result.returncode})")
        for output in (result.stdout, result.stderr):
            for line in output.splitlines():
                print(redact(line))
        failures.append(relative_path)

    if failures:
        failed_paths = ", ".join(path.as_posix() for path in failures)
        print(f"ESPHome validation failed for: {failed_paths}", file=sys.stderr)
        return 1

    print("All ESPHome configurations are valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
