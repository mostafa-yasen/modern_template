# Modern Template

A modern Python application template with best practices for code quality, testing, and dependency management.

## Features

- Modern src-layout structure
- Dependency management with Hatch and UV
- Code quality tools (Ruff, mypy)
- Testing with pytest
- Task automation with invoke
- Pre-commit hooks for quality assurance
- Documentation with Sphinx and MyST

## Installation

Follow these steps to set up the development environment:

### Prerequisites

- Python 3.9 or higher
- Git
- [UV](https://docs.astral.sh/uv/getting-started/installation/)
- [Invoke](https://www.pyinvoke.org/installing.html)

### Setup Steps

1. Clone the repository:
   ```bash
   git clone https://github.com/Smart-Vision-Technology/modern_template.git
   cd modern_template
   ```

2. Create a virtual environment:
   ```bash
   uv venv
   ```

3. Activate the virtual environment:
   - **Windows**:
     ```bash
     .venv\Scripts\activate
     ```
   - **Unix/Mac**:
     ```bash
     source .venv/bin/activate
     ```

4. Install UV (if not already installed):
   ```bash
   pip install uv
   ```

5. Install dependencies using UV:
   ```bash
   invoke sync-all
   ```

6. Install the package in editable mode:
   ```bash
   invoke install-editable
   ```

7. Install pre-commit hooks:
   ```bash
   invoke pre-commit-install
   ```

## Development Workflow

This project uses [invoke](https://www.pyinvoke.org/) for task automation. Here are the available tasks:

- `invoke sync[-all|-dev|-test|-docs]`: Synchronize dependencies from pyproject.toml
- `invoke clean`: Remove build artifacts and cache directories
- `invoke format`: Format code with Ruff
- `invoke lint`: Run linting checks with Ruff
- `invoke typecheck|test-mypy`: Run type checking with mypy
- `invoke test-full`: Run the full test suite with coverage
- `invoke test-fast`: Run only tests marked as fast
- `invoke test-unit`: Run only unit tests
- `invoke test-file <file_path>`: Run tests from a specific file
- `invoke pre-commit-install`: Install pre-commit hooks
- `invoke install-editable`: Install the package in editable mode

## Project Structure

```
modern_template/
├── .github/               # GitHub specific files
├── docs/                  # Documentation
├── src/                   # Source code
│   └── modern_template/   # Main package
├── tests/                 # Test suite
├── .gitignore             # Git ignore file
├── .pre-commit-config.yaml # Pre-commit configuration
├── mypy.ini               # MyPy configuration
├── pyproject.toml         # Project metadata and dependencies
├── pytest.ini            # Pytest configuration
├── README.md             # This file
├── ruff.ini              # Ruff configuration
└── tasks.py              # Invoke tasks
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.
