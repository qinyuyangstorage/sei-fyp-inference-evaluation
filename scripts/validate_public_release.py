from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORBIDDEN_NAMES = {"test_prediction.csv", "case.json", "test_small_50.json"}
FORBIDDEN_SUFFIXES = {".dcm", ".dicom", ".pth", ".pt", ".ckpt"}
ALLOWED_RESULT_FILES = {
    Path("results/README.md"),
    Path("results/experiments_summary.csv"),
    Path("results/experiments_summary.json"),
    Path("results/verified_metrics.json"),
}
TEXT_SUFFIXES = {".csv", ".json", ".md", ".py", ".txt", ".yaml", ".yml"}
SENSITIVE_PATTERNS = {
    "absolute macOS path": re.compile(r"/Users/[^/\s]+/"),
    "absolute Linux home path": re.compile(r"/home/[^/\s]+/"),
    "absolute Windows user path": re.compile(r"[A-Za-z]:\\\\Users\\\\", re.IGNORECASE),
    "MIMIC subject identifier": re.compile(r"\bp\d{8,}\b", re.IGNORECASE),
    "MIMIC study identifier": re.compile(r"\bs\d{8,}\b", re.IGNORECASE),
    "patient-level identifier field": re.compile(r"\b(subject_id|study_id|dicom_id|patient_id)\b", re.IGNORECASE),
}


def find_violations(root: Path = ROOT) -> list[str]:
    violations: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        relative = path.relative_to(root)
        if path.name in FORBIDDEN_NAMES or path.suffix.lower() in FORBIDDEN_SUFFIXES:
            violations.append(str(relative))
        if path.stat().st_size > 20 * 1024 * 1024:
            violations.append(f"{relative} (larger than 20 MB)")
        if relative.parts and relative.parts[0] == "results" and relative not in ALLOWED_RESULT_FILES:
            violations.append(f"{relative} (unexpected results artifact)")
        if path.suffix.lower() in TEXT_SUFFIXES and relative != Path("scripts/validate_public_release.py"):
            text = path.read_text(encoding="utf-8-sig", errors="replace")
            for label, pattern in SENSITIVE_PATTERNS.items():
                if pattern.search(text):
                    violations.append(f"{relative} ({label})")
    return sorted(set(violations))


def main() -> int:
    violations = find_violations()
    if violations:
        for violation in violations:
            print(f"FORBIDDEN: {violation}")
        return 1
    print("Public-release validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
