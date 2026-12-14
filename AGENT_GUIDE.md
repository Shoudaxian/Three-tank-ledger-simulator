# Agent operating guide

## Purpose
Help develop and verify the 3-Tank educational simulator while preserving human-approved physical assumptions and project scope.

## Allowed
- Read project files and the retained Ledger history.
- Edit `src/`, `web/`, `tests/`, and project documentation.
- Run the Python standard-library test suite and local-only simulator.
- Report defects with file paths, reproduction steps, and test evidence.

## Requires human approval
- Changing physical topology, parameter interpretation, model assumptions, or acceptance criteria.
- Installing packages, accessing external services/APIs, publishing a repository, or exposing local services beyond loopback.
- Deleting Ledger history or rewriting evidence of earlier decisions.

## Required checks
1. Run `python -m unittest discover -s tests -v`.
2. Confirm mass-balance residual is within floating-point tolerance.
3. Check levels remain between zero and the configured maximum.
4. Check input validation and the downstream-flow regression test.
5. Review staged files for API keys, tokens, personal information, and local runtime state.
6. Summarize changes and distinguish agent-generated work from human decisions.
