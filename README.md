# ai-native-qa-lab

A practical QA automation project exploring API testing, AI-assisted development,
agents, and modern CI/CD workflows.

## Milestone 1

This milestone contains a minimal pytest-based test suite for an external REST
API. The initial target is JSONPlaceholder:

- Base URL: `https://jsonplaceholder.typicode.com`
- First endpoint: `GET /posts/1`
- Python: `3.12`

## Setup

Install dependencies with uv:

```bash
uv sync
```

Optional local environment values can be copied from `.env.example` into `.env`:

```bash
API_BASE_URL=https://jsonplaceholder.typicode.com
API_TIMEOUT_SECONDS=10
```

## Validation

Run the configured checks:

```bash
uv run ruff check .
uv run mypy
uv run pytest --junitxml=test-results/junit.xml
```
