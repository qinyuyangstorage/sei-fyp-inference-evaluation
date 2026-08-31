import csv
import json
from pathlib import Path

from scripts.validate_public_release import find_violations
from scripts.validate_public_release import main as validate_public_release


def test_aggregate_results_have_expected_baseline() -> None:
    with Path("results/experiments_summary.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    beam3 = next(row for row in rows if row["experiment"] == "decoding_beam3")
    assert int(float(beam3["total_samples"])) == 3851
    assert round(float(beam3["BLEU_4"]), 4) == 0.1261
    assert round(float(beam3["chexbert_5_micro_f1"]), 3) == 0.527


def test_verified_metrics_match_raw_aggregate() -> None:
    with Path("results/experiments_summary.csv").open(newline="", encoding="utf-8-sig") as stream:
        rows = list(csv.DictReader(stream))
    verified = json.loads(Path("results/verified_metrics.json").read_text(encoding="utf-8"))
    beam3 = next(row for row in rows if row["experiment"] == "decoding_beam3")
    no_cases = next(row for row in rows if row["experiment"] == "ablation_no_sk")

    assert verified["best_recorded_decoding"]["BLEU_4"] == float(beam3["BLEU_4"])
    assert verified["best_recorded_decoding"]["CIDEr"] == float(beam3["CIDEr"])
    assert verified["ablation_no_similar_cases"]["BLEU_4"] == float(no_cases["BLEU_4"])
    assert "Not successfully reproduced" in verified["unavailable_metrics"]["F1-Radgraph-partial"]


def test_public_release_validator_passes() -> None:
    assert validate_public_release() == 0


def test_public_release_validator_blocks_patient_level_results(tmp_path: Path) -> None:
    results = tmp_path / "results"
    results.mkdir()
    identifier_field = "subject" + "_id"
    mimic_identifier = "p" + "12345678"
    (results / "predictions.csv").write_text(
        f"{identifier_field},report\n{mimic_identifier},example\n", encoding="utf-8"
    )

    violations = find_violations(tmp_path)

    assert any("unexpected results artifact" in violation for violation in violations)
    assert any("patient-level identifier field" in violation for violation in violations)
