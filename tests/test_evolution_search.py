from src.evolution_search import EvolutionConfig, EvolutionaryCircuitSearch
from src.objective import ObjectiveWeights


def test_evolution_returns_candidate() -> None:
    search = EvolutionaryCircuitSearch(
        num_qubits=3,
        noise_level=0.01,
        config=EvolutionConfig(
            population_size=16,
            generations=8,
            mutation_rate=0.7,
            crossover_rate=0.7,
            min_length=3,
            max_length=12,
        ),
        weights=ObjectiveWeights(),
        seed=7,
    )
    best, score = search.run()
    assert best.gate_count() >= 3
    assert 0.0 <= score <= 1.0
