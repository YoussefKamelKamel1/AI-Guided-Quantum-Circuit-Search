from dataclasses import dataclass
from typing import List


ALLOWED_GATES = ["H", "X", "Y", "Z", "CX", "RX", "RY", "RZ"]


@dataclass
class GateOp:
    name: str
    q0: int
    q1: int = -1
    theta: float = 0.0


@dataclass
class QuantumCircuitCandidate:
    num_qubits: int
    ops: List[GateOp]

    def gate_count(self) -> int:
        return len(self.ops)

    def depth(self) -> int:
        # Toy depth proxy: two-qubit gates are heavier.
        return sum(2 if op.name == "CX" else 1 for op in self.ops)

    def copy(self) -> "QuantumCircuitCandidate":
        return QuantumCircuitCandidate(
            num_qubits=self.num_qubits,
            ops=[GateOp(op.name, op.q0, op.q1, op.theta) for op in self.ops],
        )
