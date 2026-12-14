# 3-Tank Simulator (Assignment 001 → Assignment 002)

## Why
This project turns the Assignment 001 investigation and implementation plan into a runnable three-tank teaching simulator. It focuses on how pump inflow, inter-tank transfer and outlet flow change water levels over time, and on checking volume conservation.

## What
- Python 3 calculation engine using a fixed-step forward Euler update.
- Three tanks, two pumps (Tank 1 and Tank 3), two bidirectional links (1–2 and 2–3), and three outlets.
- Browser UI for initial levels, pump rates, duration and time step.
- Tank-level visualization, time-history chart, final flow table and CSV export.
- Nine automated tests covering flow direction, mass balance, boundaries, regression and input validation.
- Local HTTP server bound to 127.0.0.1 only; no external API or API key is used.

## Example output

![3-Tank simulator result chart](docs/result_chart.svg)

## Model and assumptions
For tank cross-sectional area A:

`dh1/dt = (qin1 - q12 - qout1) / A`
`dh2/dt = (q12 - q23 - qout2) / A`
`dh3/dt = (qin3 + q23 - qout3) / A`

The signed link flow uses an orifice approximation based on Torricelli's relation. Tank area and discharge coefficient are constant; pump rates are fixed during one run; Forward Euler is used. Example values are editable and are not calibrated measurements of the class apparatus. The supplied materials did not include the actual apparatus drawing or calibration parameters.

## Requirements
- Python 3.10 or newer (standard library only)
- A modern browser
- No pip install required

## Run
From the repository root:

```bash
python -m unittest discover -s tests -v
python app.py
```

Open http://127.0.0.1:8000 in a browser. Change the input values and select 시뮬레이션 실행. Select CSV 내보내기 to save the history.

## Project structure
- `src/three_tank.py`: physical model and numerical integration
- `app.py`: local HTTP server and JSON endpoint
- `web/`: browser interface, chart and styles
- `tests/`: automated tests
- `docs/`: assignment evidence and inspection
- `.codex/`, `.claude/`, `.agents/`: Agent client hook configuration
- `.ledger/`: Ledger workflow implementation and configuration

## Agent / Harness usage
The source archive contains a Ledger workflow and client hook configuration files. The hook configuration files are present in this repository, but the `.ledger/` runtime implementation has not yet been uploaded; therefore Ledger hooks are not runnable from a clean clone until that directory is added. The Agent may inspect files, implement the simulator, run tests and update documentation. It must not publish commits, install packages, access external APIs, or change calibration assumptions without human approval. The human decides physical assumptions, scope, parameter meanings, acceptance criteria and whether the repository is safe to publish.

## Validation
Run `python -m unittest discover -s tests -v`. The test suite checks empty-system stability, zero flow at equal levels, direction reversal, internal-transfer conservation, whole-system mass balance, level bounds and overflow accounting, downstream-flow regression, time-step stability, and invalid input rejection.

## Known limitations
- Conceptual model, not a digital twin of the physical class apparatus.
- No sensor noise, changing tank geometry, valve dynamics, pump dynamics or controller is modeled.
- The HTTP server is intended for local demonstration and is not hardened for public deployment.
- Independent inspection could not execute its loopback HTTP smoke test because that inspection environment denied socket access. Verify HTTP behavior on the target machine.

## References
See [docs/references.md](docs/references.md).
