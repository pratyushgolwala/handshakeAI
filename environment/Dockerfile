# Pinned by digest for a reproducible build (multi-arch index digest for
# python:3.12-slim-bookworm, resolved from Docker Hub). Update the digest
# deliberately when you want to move to a newer base image.
FROM python:3.12-slim-bookworm@sha256:8a7e7cc04fd3e2bd787f7f24e22d5d119aa590d429b50c95dfe12b3abe52f48b

# Test tooling is baked into the image so verification runs offline and
# deterministically. pytest is a test runner, not a solution hint.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is shipped into the agent environment.
# NOTE: no reference solution is copied in — the agent must solve the task.
COPY access.log /app/access.log
