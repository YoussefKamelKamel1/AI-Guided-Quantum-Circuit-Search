import math
from src.circuit_representation import QuantumCircuitCandidate


def toy_fidelity_estimate(circuit: QuantumCircuitCandidate, noise_level: float) -> float:
    """A lightweight fidelity proxy.

    Assumes each gate contributes multiplicative noise and two-qubit gates are noisier.
    """
    if circuit.gate_count() == 0:
        return 0.0

    score = 1.0
    for op in circuit.ops:
        if op.name == "CX":
            score *= (1.0 - 2.2 * noise_level)
        else:
            score *= (1.0 - 1.0 * noise_level)

    # Penalize very deep circuits using a smooth decay term.
    score *= math.exp(-0.01 * circuit.depth())
    return max(0.0, min(1.0, score))
