from src.circuit_representation import GateOp, QuantumCircuitCandidate
from src.objective import ObjectiveWeights, circuit_objective


def test_objective_range() -> None:
    c = QuantumCircuitCandidate(
        num_qubits=2,
        ops=[GateOp("H", 0), GateOp("CX", 0, 1), GateOp("RZ", 1, theta=0.3)],
    )
    score = circuit_objective(
        c,
        noise_level=0.01,
        max_gates=20,
        max_depth=40,
        weights=ObjectiveWeights(),
    )
    assert 0.0 <= score <= 1.0
