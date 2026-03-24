import yaml
from src.search_engine import AIGuidedSearchEngine


def test_search_engine_runs() -> None:
    cfg = {
        "problem": {"num_qubits": 3, "noise_level": 0.01},
        "objective": {"fidelity_weight": 0.7, "gate_weight": 0.2, "depth_weight": 0.1},
        "evolution": {
            "population_size": 20,
            "generations": 10,
            "mutation_rate": 0.65,
            "crossover_rate": 0.75,
            "min_length": 3,
            "max_length": 14,
        },
        "transformer_policy": {"seed": 42, "seed_candidates": 5},
        "runtime": {"seed": 42, "output_path": "outputs/result.json"},
    }

    result = AIGuidedSearchEngine(cfg).run()
    assert 0.0 <= result.best_score <= 1.0
    assert result.gate_count > 0
    assert result.depth > 0
