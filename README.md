# AI-Guided Quantum Circuit Search

AI-Guided Quantum Circuit Search is a research framework for automatically discovering quantum circuits using evolutionary search and transformer-guided generation.

## Problem

Designing quantum circuits manually is slow and often suboptimal. Human-designed circuits can use unnecessary gates and may not achieve the best fidelity under realistic noise.

## Idea

Use AI-driven search methods to discover circuit topologies automatically:
- Evolutionary algorithms for global search
- Transformer policy for learned circuit proposals
- Multi-objective optimization over gate count and fidelity

## Goal

Find quantum circuits with:
- Fewer gates
- Better fidelity

## Key Features

- Evolutionary search with mutation and crossover
- Lightweight transformer policy for guided candidate generation
- Multi-objective scoring (fidelity, gate count, depth)
- Config-driven experiments for reproducibility
- Baseline comparison against random search

## Project Structure

```text
AI-Guided-Quantum-Circuit-Search/
├── src/
│   ├── __init__.py
│   ├── circuit_representation.py
│   ├── objective.py
│   ├── simulator.py
│   ├── evolution_search.py
│   ├── transformer_policy.py
│   └── search_engine.py
├── scripts/
│   ├── run_search.py
│   └── run_benchmark.py
├── configs/
│   └── default.yaml
├── tests/
│   ├── test_objective.py
│   ├── test_evolution_search.py
│   └── test_search_engine.py
├── docs/
│   ├── ARCHITECTURE.md
│   └── ROADMAP.md
├── data/
├── outputs/
├── notebooks/
├── pyproject.toml
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Quick Start

```bash
python scripts/run_search.py --config configs/default.yaml
```

## Example Output

The search prints the best discovered circuit and metrics:
- Fidelity score
- Gate count
- Circuit depth
- Composite objective value

## Research Directions

- Replace toy simulator with Qiskit Aer or hardware backends
- Train transformer policy from high-performing circuit datasets
- Add hardware-aware constraints (connectivity, native gate sets)

## Next Steps

See docs/ROADMAP.md for phased next steps and milestones.

## License

MIT
