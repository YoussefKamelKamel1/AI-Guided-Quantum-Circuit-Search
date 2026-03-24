from dataclasses import dataclass
from typing import Dict, List

from src.evolution_search import EvolutionConfig, EvolutionaryCircuitSearch
from src.objective import ObjectiveWeights
from src.transformer_policy import TransformerPolicyStub


@dataclass
class SearchResult:
    best_score: float
    gate_count: int
    depth: int
    fidelity_estimate: float
    source: str


class AIGuidedSearchEngine:
    def __init__(self, cfg: Dict):
        self.cfg = cfg
        self.num_qubits = cfg["problem"]["num_qubits"]
        self.noise_level = cfg["problem"]["noise_level"]

        weights_cfg = cfg["objective"]
        self.weights = ObjectiveWeights(
            fidelity_weight=weights_cfg["fidelity_weight"],
            gate_weight=weights_cfg["gate_weight"],
            depth_weight=weights_cfg["depth_weight"],
        )

        evo_cfg = cfg["evolution"]
        self.evo = EvolutionaryCircuitSearch(
            num_qubits=self.num_qubits,
            noise_level=self.noise_level,
            config=EvolutionConfig(
                population_size=evo_cfg["population_size"],
                generations=evo_cfg["generations"],
                mutation_rate=evo_cfg["mutation_rate"],
                crossover_rate=evo_cfg["crossover_rate"],
                min_length=evo_cfg["min_length"],
                max_length=evo_cfg["max_length"],
            ),
            weights=self.weights,
            seed=cfg["runtime"].get("seed", 42),
        )

        policy_cfg = cfg["transformer_policy"]
        self.policy = TransformerPolicyStub(
            num_qubits=self.num_qubits,
            seed=policy_cfg.get("seed", 42),
        )
        self.seed_count = policy_cfg.get("seed_candidates", 8)

    def run(self) -> SearchResult:
        seeds = []
        for _ in range(self.seed_count):
            length = self.cfg["evolution"]["min_length"] + 2
            seeds.append(self.policy.propose(length=length))

        best, score = self.evo.run(seed_population=seeds)

        # Import here to avoid circular imports.
        from src.simulator import toy_fidelity_estimate

        fidelity = toy_fidelity_estimate(best, self.noise_level)
        return SearchResult(
            best_score=score,
            gate_count=best.gate_count(),
            depth=best.depth(),
            fidelity_estimate=fidelity,
            source="evolution+transformer-seeds",
        )
