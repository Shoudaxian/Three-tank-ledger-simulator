# Requirements Traceability

| ID | Requirement | Implementation | Verification | Status |
|---|---|---|---|---|
| R-01 | Dynamic levels for three tanks | `src/three_tank.py` | Run simulation and inspect history | Implemented |
| R-02 | Two pump inflows | `src/three_tank.py` | Change pump rates and compare results | Implemented |
| R-03 | Bidirectional inter-tank flow | `src/three_tank.py` | Flow sign reversal unit test | Implemented |
| R-04 | Individual tank outlets | `src/three_tank.py` | Whole-system mass-balance test | Implemented |
| R-05 | Level bounds and overflow | `src/three_tank.py` | Bounds and overflow unit test | Implemented |
| R-06 | Time-series chart and tank visualization | `web/index.html`, `web/app.js`, `web/style.css` | Browser run | Implemented; browser automation not run |
| R-07 | Editable inputs and CSV export | `web/` | Change inputs and export CSV | Implemented; manual browser check recommended |
| R-08 | Volume/mass-balance verification | `src/three_tank.py`, `tests/test_three_tank.py` | Conservation and residual assertions | Implemented |
| R-09 | Reject invalid input | `src/three_tank.py`, `app.py` | Unit test and API 400 code path | Implemented; HTTP runtime smoke not independently verified in inspection |
| R-10 | First-run instructions | `README.md` | Follow README from a clean clone | Documented |
| R-11 | Agent/Harness configuration | `AGENTS.md`, `AGENT_GUIDE.md`, `.codex/`, `.claude/`, `.agents/` | Inspect operating guide and client hook configuration | Partial: `.ledger/` runtime source still needs uploading |
| R-12 | Calibrate to actual class apparatus | Not implemented | Requires apparatus drawing and measured parameters | Not implemented; source materials did not include calibration data |
| R-13 | Public GitHub repository | https://github.com/Shoudaxian/Three-tank-ledger-simulator | Open URL while logged out | Public repository created; core source/docs uploaded; final audit pending |

## Scope changes and omissions
The initial investigation did not include the actual apparatus drawing or calibrated values. Assignment 002 therefore uses an educational reference model and editable example parameters; it does not claim to reproduce the physical class apparatus. HTTP behavior was not independently smoke-tested during the independent inspection because that environment denied loopback socket access. These limitations are retained rather than reported as completed work.
