import random
from dataclasses import dataclass
from typing import List, Tuple

from src.circuit_representation import ALLOWED_GATES, GateOp, QuantumCircuitCandidate
from src.objective import ObjectiveWeights, circuit_objective


@dataclass
class EvolutionConfig:
    population_size: int
    generations: int
    mutation_rate: float
    crossover_rate: float
    min_length: int
    max_length: int


class EvolutionaryCircuitSearch:
    def __init__(
        self,
        num_qubits: int,
        noise_level: float,
        config: EvolutionConfig,
        weights: ObjectiveWeights,
        seed: int = 42,
    ):
        self.num_qubits = num_qubits
        self.noise_level = noise_level
        self.config = config
        self.weights = weights
        self.rng = random.Random(seed)

    def _random_op(self) -> GateOp:
        g = self.rng.choice(ALLOWED_GATES)
        q0 = self.rng.randrange(self.num_qubits)
        if g == "CX":
            q1 = self.rng.randrange(self.num_qubits)
            while q1 == q0:
                q1 = self.rng.randrange(self.num_qubits)
            return GateOp(name=g, q0=q0, q1=q1)
        if g in ["RX", "RY", "RZ"]:
            return GateOp(name=g, q0=q0, theta=self.rng.uniform(-3.14159, 3.14159))
        return GateOp(name=g, q0=q0)

    def _random_circuit(self) -> QuantumCircuitCandidate:
        length = self.rng.randint(self.config.min_length, self.config.max_length)
        return QuantumCircuitCandidate(
            num_qubits=self.num_qubits,
            ops=[self._random_op() for _ in range(length)],
        )

    def _score(self, c: QuantumCircuitCandidate) -> float:
        return circuit_objective(
            c,
            noise_level=self.noise_level,
            max_gates=max(1, self.config.max_length),
            max_depth=max(1, self.config.max_length * 2),
            weights=self.weights,
        )

    def _mutate(self, c: QuantumCircuitCandidate) -> QuantumCircuitCandidate:
        out = c.copy()
        if not out.ops:
            out.ops.append(self._random_op())
            return out

        if self.rng.random() < 0.4 and len(out.ops) < self.config.max_length:
            out.ops.insert(self.rng.randrange(len(out.ops) + 1), self._random_op())
        elif self.rng.random() < 0.4 and len(out.ops) > self.config.min_length:
            out.ops.pop(self.rng.randrange(len(out.ops)))
        else:
            out.ops[self.rng.randrange(len(out.ops))] = self._random_op()
        return out

    def _crossover(self, a: QuantumCircuitCandidate, b: QuantumCircuitCandidate) -> QuantumCircuitCandidate:
        if not a.ops or not b.ops:
            return a.copy()
        cut_a = self.rng.randrange(1, len(a.ops) + 1)
        cut_b = self.rng.randrange(1, len(b.ops) + 1)
        child_ops = a.ops[:cut_a] + b.ops[cut_b:]
        child_ops = child_ops[: self.config.max_length]
        if len(child_ops) < self.config.min_length:
            while len(child_ops) < self.config.min_length:
                child_ops.append(self._random_op())
        return QuantumCircuitCandidate(num_qubits=self.num_qubits, ops=child_ops)

    def _tournament(self, pop: List[QuantumCircuitCandidate], k: int = 3) -> QuantumCircuitCandidate:
        participants = [self.rng.choice(pop) for _ in range(k)]
        participants.sort(key=self._score, reverse=True)
        return participants[0]

    def run(self, seed_population: List[QuantumCircuitCandidate] | None = None) -> Tuple[QuantumCircuitCandidate, float]:
        pop = seed_population[:] if seed_population else []
        while len(pop) < self.config.population_size:
            pop.append(self._random_circuit())

        best = max(pop, key=self._score)
        best_score = self._score(best)

        for _ in range(self.config.generations):
            pop = sorted(pop, key=self._score, reverse=True)
            next_pop = pop[: max(2, self.config.population_size // 10)]

            while len(next_pop) < self.config.population_size:
                p1 = self._tournament(pop)
                p2 = self._tournament(pop)
                child = p1.copy()
                if self.rng.random() < self.config.crossover_rate:
                    child = self._crossover(p1, p2)
                if self.rng.random() < self.config.mutation_rate:
                    child = self._mutate(child)
                next_pop.append(child)

            pop = next_pop
            g_best = max(pop, key=self._score)
            g_score = self._score(g_best)
            if g_score > best_score:
                best, best_score = g_best, g_score

        return best, best_score
