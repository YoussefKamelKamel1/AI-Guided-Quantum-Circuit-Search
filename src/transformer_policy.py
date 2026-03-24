import random
from typing import List
from src.circuit_representation import ALLOWED_GATES, GateOp, QuantumCircuitCandidate


class TransformerPolicyStub:
    """A lightweight placeholder for a transformer-based circuit proposal policy.

    This stub mimics a learned model by biasing toward shorter, lower-cost operations.
    """

    def __init__(self, num_qubits: int, seed: int = 42):
        self.num_qubits = num_qubits
        self.rng = random.Random(seed)

    def propose(self, length: int) -> QuantumCircuitCandidate:
        ops: List[GateOp] = []
        gate_bias = ["H", "RX", "RY", "RZ", "CX"]
        for _ in range(length):
            g = self.rng.choice(gate_bias)
            q0 = self.rng.randrange(self.num_qubits)
            if g == "CX":
                q1 = self.rng.randrange(self.num_qubits)
                while q1 == q0:
                    q1 = self.rng.randrange(self.num_qubits)
                ops.append(GateOp(name=g, q0=q0, q1=q1))
            elif g in ["RX", "RY", "RZ"]:
                theta = self.rng.uniform(-3.14159, 3.14159)
                ops.append(GateOp(name=g, q0=q0, theta=theta))
            else:
                ops.append(GateOp(name=g, q0=q0))

        return QuantumCircuitCandidate(num_qubits=self.num_qubits, ops=ops)
