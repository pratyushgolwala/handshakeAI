#!/bin/bash
# Reference solution runner. Harbor executes this to verify the task is solvable
# (oracle run should PASS with reward 1).
set -euo pipefail

python3 /solution/solve.py
