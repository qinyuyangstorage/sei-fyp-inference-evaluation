from __future__ import annotations

import json
from pathlib import Path


def main() -> int:
    summary = json.loads(Path("results/verified_metrics.json").read_text(encoding="utf-8"))
    best = summary["best_recorded_decoding"]
    no_cases = summary["ablation_no_similar_cases"]
    print(f"best_decoding={','.join(best['equivalent_experiments'])}")
    print(f"selection_rule={summary['selection_rule']}")
    print(f"samples={best['total_samples']}")
    print(f"bleu4={best['BLEU_4']:.4f}")
    print(f"rouge_l={best['ROUGE_L']:.4f}")
    print(f"cider={best['CIDEr']:.4f}")
    print(f"chexbert_5_micro_f1={best['chexbert_5_micro_f1']:.4f}")
    print(f"no_similar_cases_bleu4={no_cases['BLEU_4']:.4f}")
    print("radgraph_status=unavailable")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
