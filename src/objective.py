from dataclasses import dataclass
from src.circuit_representation import QuantumCircuitCandidate
from src.simulator import toy_fidelity_estimate


@dataclass
class ObjectiveWeights:
    fidelity_weight: float = 0.7
    gate_weight: float = 0.2
    depth_weight: float = 0.1


def circuit_objective(
    circuit: QuantumCircuitCandidate,
    noise_level: float,
    max_gates: int,
    max_depth: int,
    weights: ObjectiveWeights,
) -> float:
    fidelity = toy_fidelity_estimate(circuit, noise_level)
    gate_term = 1.0 - min(1.0, circuit.gate_count() / max_gates)
    depth_term = 1.0 - min(1.0, circuit.depth() / max_depth)

    return (
        weights.fidelity_weight * fidelity
        + weights.gate_weight * gate_term
        + weights.depth_weight * depth_term
    )
