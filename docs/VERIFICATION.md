# Verification

Reviewed on 2026-12-12. These are development checks, not a claim of production certification.

## Checks performed

42 tests passed: mutual exclusion and completion for 2, 3, 10, and 20 processes across 10 seeds, plus deterministic replay and invalid input.

## Not covered

A simulated network cannot establish behavior under real packet loss or machine failures.

## Repeat the checks

Use the commands in the repository README. GitHub Actions repeats the committed build/test workflow on pushes and pull requests.
