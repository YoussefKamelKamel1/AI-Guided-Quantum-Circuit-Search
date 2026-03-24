import argparse
import json
from pathlib import Path

import yaml

from src.search_engine import AIGuidedSearchEngine


def main() -> int:
    parser = argparse.ArgumentParser(description="Run AI-guided quantum circuit search")
    parser.add_argument("--config", type=str, default="configs/default.yaml")
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    engine = AIGuidedSearchEngine(cfg)
    result = engine.run()

    output_path = Path(cfg["runtime"]["output_path"])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "best_score": result.best_score,
        "gate_count": result.gate_count,
        "depth": result.depth,
        "fidelity_estimate": result.fidelity_estimate,
        "source": result.source,
    }
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    print("Best result")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
