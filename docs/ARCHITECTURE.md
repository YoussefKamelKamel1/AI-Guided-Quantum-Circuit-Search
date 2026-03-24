# Architecture

## Overview

The system combines two search mechanisms:
- Transformer-guided candidate seeding
- Evolutionary optimization for objective maximization

## Components

1. circuit_representation.py
- Candidate circuit datatype
- Gate operation schema

2. simulator.py
- Lightweight fidelity proxy
- Noise-aware scoring primitive

3. objective.py
- Multi-objective function that balances:
  - fidelity
  - gate count
  - depth

4. transformer_policy.py
- Proposal model stub for learned sequence generation
- Can be replaced with a trained transformer

5. evolution_search.py
- Population evolution
- Tournament selection
- Mutation and crossover operators

6. search_engine.py
- Orchestrates policy seeding + evolutionary search
- Returns compact result object

## Execution Flow

1. Load config
2. Build objective and search modules
3. Generate seed circuits from policy
4. Run evolution over generations
5. Return best circuit metrics
6. Save output JSON
