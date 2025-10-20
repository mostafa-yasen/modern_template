# GitHub Actions Workflows

This document describes the GitHub Actions workflows used in this project to ensure code quality, security, and reliability.

## Overview

The project uses automated GitHub Actions workflows to maintain high code quality standards. All workflows are triggered on pushes and pull requests to the `main` branch, ensuring that every change is validated before being merged.

## Available Workflows

The following workflows are configured in the `.github/workflows/` directory:

1. [Pre-commit](#pre-commit-workflow)
2. [Code Quality](#code-quality-workflow)
3. [Security](#security-workflow)
4. [Tests](#tests-workflow)

---

## Pre-commit Workflow

**File**: `.github/workflows/pre-commit.yml`

**Purpose**: Ensures all code changes comply with pre-commit hooks configured in the project.

### Triggers
- Push to `main` branch
- Pull requests targeting `main` branch

### What it Does
- Sets up Python 3.13 environment
- Installs pre-commit package
- Caches pre-commit hooks for faster execution
- Runs all pre-commit hooks on all files in the repository

### Key Steps
1. Checks out the repository
2. Sets up Python with pip caching
3. Installs pre-commit
4. Caches the pre-commit hooks directory (~/.cache/pre-commit)
5. Executes `pre-commit run --all-files`

---

## Code Quality Workflow

**File**: `.github/workflows/code-quality.yml`

**Purpose**: Performs comprehensive code quality checks including linting, formatting, and type checking.

### Triggers
- Push to `main` branch
- Pull requests targeting `main` branch

### What it Does
This workflow consists of two parallel jobs:

#### 1. Ruff Job
- **Linting**: Checks code for potential errors and style violations
- **Format Checking**: Verifies code formatting without making changes

#### 2. MyPy Job
- **Type Checking**: Validates type hints and catches type-related errors

### Key Steps

**Ruff Job:**
1. Checks out the repository
2. Sets up Python 3.13 with pip caching
3. Installs dependencies using UV and invoke
4. Runs linting: `.venv/bin/ruff check src/ tests/`
5. Runs format check: `.venv/bin/ruff format --check src/ tests/`

**MyPy Job:**
1. Checks out the repository
2. Sets up Python 3.13 with pip caching
3. Installs dependencies using UV and invoke
4. Runs type checking: `.venv/bin/mypy --config-file mypy.ini src/`

---

## Security Workflow

**File**: `.github/workflows/security.yml`

**Purpose**: Performs security analysis to identify potential vulnerabilities in the codebase.

### Triggers
- Push to `main` branch
- Pull requests targeting `main` branch

### What it Does
- Runs static security analysis using Bandit
- Identifies common security issues in Python code
- Checks for hardcoded passwords, SQL injection risks, and other vulnerabilities

### Key Steps
1. Checks out the repository
2. Sets up Python 3.13 environment
3. Installs Bandit security scanner
4. Performs security analysis: `bandit -c pyproject.toml --recursive .`

**Note**: This workflow uses slightly older action versions (actions/checkout@v3 and actions/setup-python@v4) compared to other workflows.

### Configuration
The Bandit configuration is defined in `pyproject.toml`:
- Excludes: `.venv`, `tests`, `docs` directories
- Skips: B101 (assert statements)

---

## Tests Workflow

**File**: `.github/workflows/tests.yml`

**Purpose**: Runs the full test suite with code coverage reporting.

### Triggers
- Push to `main` branch
- Pull requests targeting `main` branch

### What it Does
- Executes all tests using pytest
- Generates code coverage reports
- Enforces minimum 80% code coverage
- Uploads coverage reports as artifacts

### Key Steps
1. Checks out the repository
2. Sets up Python 3.13 with pip caching
3. Installs dependencies using UV and invoke
4. Installs the package in editable mode
5. Runs pytest with coverage: `.venv/bin/pytest --cov=src --cov-report=xml --cov-report=html --cov-fail-under=80`
6. Uploads coverage reports (XML and HTML) as artifacts with 7-day retention

### Coverage Reports
After each run, coverage reports are available as downloadable artifacts:
- `coverage.xml`: XML format for CI integration
- `htmlcov/`: HTML report for detailed coverage analysis

---

## Workflow Status

You can monitor the status of all workflows on the repository's Actions page:
```
https://github.com/Smart-Vision-Technology/modern_template/actions
```

## Common Issues and Troubleshooting

### Pre-commit Failures
If the pre-commit workflow fails:
1. Run `pre-commit run --all-files` locally to see the errors
2. Fix the identified issues
3. Commit and push your changes

### Code Quality Failures
If linting or type checking fails:
1. Run `invoke lint` locally to see linting errors
2. Run `invoke format` to auto-format your code
3. Run `invoke typecheck` to see type errors
4. Fix the issues and commit

### Security Workflow Failures
If Bandit identifies security issues:
1. Review the security report in the workflow logs
2. Address the identified vulnerabilities
3. If it's a false positive, consider adding it to the skip list in `pyproject.toml`

### Test Failures
If tests fail or coverage is below 80%:
1. Run `invoke test-full` locally to reproduce the failure
2. Fix failing tests or add missing test coverage
3. Ensure coverage meets the 80% threshold
4. Commit and push your changes

## Best Practices

- **Always run workflows locally** before pushing to catch issues early
- **Review workflow logs** to understand failures
- **Keep dependencies updated** to benefit from the latest improvements
- **Maintain test coverage** above the 80% threshold
- **Address security issues** promptly when identified
