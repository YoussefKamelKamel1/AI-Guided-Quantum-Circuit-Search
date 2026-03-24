# Roadmap and Next Steps

## Phase 1: Baseline Framework (Complete)
- Core circuit representation
- Evolutionary search
- Transformer-guided seed policy stub
- Multi-objective fitness
- Unit tests and scripts

## Phase 2: Better Fidelity Modeling (Next)
- Integrate Qiskit Aer simulator
- Add target-state and unitary-based fidelity metrics
- Add hardware noise models

## Phase 3: Learned Proposal Policy
- Build dataset from high-performing circuits
- Train transformer to predict useful next gates
- Compare against random and heuristic policies

## Phase 4: Hardware-Aware Search
- Add backend constraints (coupling map, native gates)
- Include transpilation cost in objective
- Optimize for specific devices

## Milestones

1. v0.1.0
- Complete baseline search and benchmark scripts

2. v0.2.0
- Real simulator fidelity and extended metrics

3. v0.3.0
- Trained transformer proposal model

4. v1.0.0
- Hardware-aware production research framework

## Immediate Action Plan

1. Run baseline benchmark
- python scripts/run_benchmark.py --trials 500

2. Add Qiskit support
- Add optional qiskit dependency and simulator adapter

3. Collect training data
- Save top-k circuits each run for policy learning

4. Add CI
- Run tests on push and PR
