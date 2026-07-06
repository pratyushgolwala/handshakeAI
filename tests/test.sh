#!/bin/bash
# Harbor verifier entrypoint.
# pytest and pytest-json-ctrf are baked into environment/Dockerfile, so we just
# run pytest here (no verify-time installs) and write the reward signal.
set -uo pipefail

mkdir -p /logs/verifier

# Keep set -e off so we can read pytest's exit code instead of aborting on it.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
exit_code=$?

if [ "$exit_code" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

# The reward file is the source of truth, so always exit clean.
exit 0
