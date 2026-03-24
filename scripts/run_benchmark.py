import argparse
import json
import random

import yaml

from src.circuit_representation import GateOp, QuantumCircuitCandidate
from src.objective import ObjectiveWeights, circuit_objective
from src.search_engine import AIGuidedSearchEngine


def random_baseline(cfg: dict, trials: int = 100) -> float:
    rng = random.Random(cfg["runtime"].get("seed", 42))
    num_qubits = cfg["problem"]["num_qubits"]
    noise_level = cfg["problem"]["noise_level"]
    evo = cfg["evolution"]
    weights_cfg = cfg["objective"]
    weights = ObjectiveWeights(
        fidelity_weight=weights_cfg["fidelity_weight"],
        gate_weight=weights_cfg["gate_weight"],
        depth_weight=weights_cfg["depth_weight"],
    )

    best = 0.0
    gates = ["H", "X", "Y", "Z", "CX", "RX", "RY", "RZ"]

    for _ in range(trials):
        length = rng.randint(evo["min_length"], evo["max_length"])
        ops = []
        for _ in range(length):
            g = rng.choice(gates)
            q0 = rng.randrange(num_qubits)
            q1 = -1
            theta = 0.0
            if g == "CX":
                q1 = rng.randrange(num_qubits)
                while q1 == q0:
                    q1 = rng.randrange(num_qubits)
            if g in ["RX", "RY", "RZ"]:
                theta = rng.uniform(-3.14159, 3.14159)
            ops.append(GateOp(name=g, q0=q0, q1=q1, theta=theta))

        c = QuantumCircuitCandidate(num_qubits=num_qubits, ops=ops)
        s = circuit_objective(
            c,
            noise_level=noise_level,
            max_gates=evo["max_length"],
            max_depth=evo["max_length"] * 2,
            weights=weights,
        )
        best = max(best, s)

    return best


def main() -> int:
    parser = argparse.ArgumentParser(description="Benchmark AI-guided search against random baseline")
    parser.add_argument("--config", type=str, default="configs/default.yaml")
    parser.add_argument("--trials", type=int, default=200)
    args = parser.parse_args()

    with open(args.config, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    ai = AIGuidedSearchEngine(cfg).run()
    rnd = random_baseline(cfg, trials=args.trials)

    report = {
        "ai_best_score": ai.best_score,
        "random_best_score": rnd,
        "improvement": ai.best_score - rnd,
        "ai_gate_count": ai.gate_count,
        "ai_fidelity_estimate": ai.fidelity_estimate,
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
