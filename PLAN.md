# Next Steps Plan

## Immediate

1. Baseline benchmark
- Run benchmark script with larger trial count and save results.

2. Fidelity upgrade
- Integrate a real simulator backend (Qiskit Aer) for accurate fidelity.

3. Data pipeline
- Save top circuits from each run as training data.

## Short Term

1. Train transformer proposer
- Train a sequence model to propose promising gate sequences.

2. Improve objective
- Add target-unitary error and hardware transpilation cost.

3. Add CI
- Run tests automatically on push and pull request.

## Mid Term

1. Hardware-aware search
- Add coupling map constraints and native gate set constraints.

2. Multi-objective Pareto tracking
- Keep Pareto front for fidelity, gate count, and depth.

3. Reporting
- Auto-generate experiment reports and comparison plots.

## Success Metrics

- Higher fidelity than random baseline
- Lower average gate count for similar fidelity
- Stable improvement across multiple random seeds
