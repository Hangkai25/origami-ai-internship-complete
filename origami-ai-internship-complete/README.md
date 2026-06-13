# Origami AI Internship — Mini PIC 2.0 Simulation Stack

This repository is a build-from-scratch, open-source simulation project inspired by the Origami AI / PIC 2.0 internship plan.

It does **not** use proprietary SDKs, robot hardware, cloud services, or private source code. The implementation focuses on a lightweight but complete demonstration of a six-stage robotics intelligence pipeline:

```text
observation
  → AMDC sensor calibration
  → STUM uncertainty estimation
  → HTD-IRL task planning
  → GRPO decision selection
  → SEOM safety validation
  → CRL-MRS fleet coordination
  → action
```

The code is designed for a GitHub portfolio / internship progress submission. It favors reproducible simulations, plots, clean interfaces, and readable implementation over large-scale RL training.

## Highlights

- Full PIC2Pipeline interface with all six conceptual modules
- Sensor drift simulation and AMDC-inspired online calibration
- STUM-style uncertainty scoring and three-tier alert gating
- SEOM-style gridworld safety rules and action filtering
- GRPO-inspired group-relative action selection
- HTD-IRL-style task DAG planning and local replanning
- CRL-MRS-style multi-agent coordination reward
- SHA-256 audit chain for safety decisions
- Capstone medication-delivery simulation
- Result plots and JSON metrics

## Repository Structure

```text
.
├── models/                  # Shared pipeline and model modules
├── utils/                   # Metrics, plotting, reproducibility, audit utilities
├── week1/                   # Environment bootstrap + pipeline skeleton
├── week2/                   # AMDC sensor drift and calibration
├── week3/                   # STUM uncertainty and alert gating
├── week4/                   # SEOM safety gridworld
├── week5/                   # GRPO relative action selection
├── week6/                   # HTD-IRL planning + CRL-MRS coordination
├── week7/                   # Integrated pipeline + audit trail
├── week8/                   # Capstone medication delivery scenario
├── configs/                 # Experiment configs
├── docs/                    # Progress report and design notes
├── results/                 # Generated plots and metrics
└── tests/                   # Lightweight unit tests
```

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_all_demos.py
```

## Current Status

| Area | Status | Implementation |
|---|---:|---|
| AMDC | Complete demo | Drift injection + EMA correction |
| STUM | Complete demo | Simulated uncertainty + alert gate |
| HTD-IRL | Complete demo | DAG planner + replanning |
| GRPO | Complete demo | Group-relative action scoring |
| SEOM | Complete demo | Rule-based safety filter |
| CRL-MRS | Complete demo | Cooperative meta-reward |
| Integration | Complete demo | End-to-end PIC2Pipeline |
| Capstone | Complete demo | Medication delivery scenario |

## Notes

This project is a simulation scaffold rather than a production robotics system. Expensive training tasks are represented with fast, reproducible approximations so the repository can be reviewed and executed quickly.
