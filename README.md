# 3-Tank Simulator

A runnable educational simulator for water-level changes in three connected tanks.

## Features
- Python calculation engine using fixed-step Forward Euler integration.
- Three tanks, two pump inputs, two bidirectional links, and three outlets.
- Browser UI for initial levels, pump rates, duration, and time step.
- Tank visualization, history chart, flow summary, and CSV export.
- Automated tests for flow direction, mass balance, boundaries, regression, and input validation.

## Requirements
Python 3.10+, modern browser. Standard library only; no pip install or API key required.

## Run
```bash
python -m unittest discover -s tests -v
python app.py
```
Open http://127.0.0.1:8000.

## Model limitations
Constant tank area and discharge coefficient, idealized orifice flow, fixed pump rates, and Forward Euler integration are used. This is an educational example, not a calibrated digital twin of the class apparatus. Actual apparatus drawings and calibration measurements were not available.

## Agent / Harness
Agent operating guidance and client hook configuration are included. The separate Ledger runtime folder is not currently present in this repository, so Ledger hooks that call `.ledger/hooks.py` are not runnable from a clean clone. The human decides scope, physical assumptions, acceptance criteria, and publication. Agent assistance is used for implementation drafts, tests, review, and documentation.

## Structure
- `src/three_tank.py`: simulation model
- `app.py`: local HTTP server
- `web/`: browser UI
- `tests/`: automated tests
- `docs/`: plan, traceability, references, inspection notes
- `AGENTS.md`, `AGENT_GUIDE.md`, `.codex/`, `.claude/`, `.agents/`: Agent instructions and hooks
