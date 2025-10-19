import shutil
import sys
from pathlib import Path
from typing import Optional, Union

from invoke import Context, task

# Define common paths
SRC_DIR = Path("src")
TESTS_DIR = Path("tests")
VENV_DIR = (
    Path(".venv") / "Scripts" if sys.platform == "win32" else Path(".venv") / "bin"
)


@task(name="sync-dev")
def sync_dev(ctx: Context) -> None:
    """Synchronize and install dev dependencies from pyproject.toml using UV."""
    ctx.run("uv sync --dev", pty=sys.platform != "win32")


@task(name="sync-test")
def sync_test(ctx: Context) -> None:
    """Synchronize and install test dependencies from pyproject.toml using UV."""
    ctx.run("uv sync --group test", pty=sys.platform != "win32")


@task(name="sync-docs")
def sync_docs(ctx: Context) -> None:
    """Synchronize and install docs dependencies from pyproject.toml using UV."""
    ctx.run("uv sync --group docs", pty=sys.platform != "win32")


@task(name="sync-all")
def sync_all(ctx: Context) -> None:
    """Synchronize and install test dependencies from pyproject.toml using UV."""
    ctx.run("uv sync --all-groups", pty=sys.platform != "win32")


@task
def clean(ctx: Context, all: bool = False) -> None:
    """Remove build artifacts, cache directories, etc.

    Args:
        all: If True, also removes the .venv directory (asks for confirmation)
    """
    patterns = [
        "**/__pycache__",
        "**/.pytest_cache",
        "**/.coverage",
        "**/.mypy_cache",
        "**/.ruff_cache",
        "**/*.pyc",
        "**/*.pyo",
        "**/*.pyd",
        "build/",
        "dist/",
        "*.egg-info",
    ]

    for pattern in patterns:
        for path in Path(".").glob(pattern):
            if path.is_dir():
                shutil.rmtree(path)
            else:
                path.unlink()

    if all and VENV_DIR.exists():
        answer = input(f"Are you sure you want to delete {VENV_DIR}? [y/N] ")
        if answer.lower() == "y":
            shutil.rmtree(VENV_DIR)
            print(f"Removed {VENV_DIR}")


@task
def format(
    ctx: Context,
    path: Optional[str] = None,
    check: Optional[bool] = False,
) -> None:
    """Run Ruff format on the codebase.

    Args:
        path: Optional path to format. If not specified, formats the entire project.
    """
    paths = path if path else f"{SRC_DIR} {TESTS_DIR}"
    _check: str = "--check" if check else ""
    ctx.run(f"ruff format {paths} {_check}", pty=sys.platform != "win32")


@task
def lint(ctx: Context, path: Optional[str] = None) -> None:
    """Run Ruff linting on the codebase.

    Args:
        path: Optional path to lint. If not specified, lints the entire project.
    """
    paths = path if path else f"{SRC_DIR} {TESTS_DIR}"
    ctx.run(f"ruff check {paths}", pty=sys.platform != "win32")


@task
def typecheck(ctx: Context, path: Optional[Union[str, Path]] = None) -> None:
    """Run mypy type checking on the src directory.

    Args:
        path: Optional path to typecheck. If not specified, checks the src directory.
    """
    target = path if path else SRC_DIR
    ctx.run(f"mypy {target}", pty=sys.platform != "win32")


@task(name="test-full")
def test_full(ctx: Context) -> None:
    """Run the full pytest suite with coverage report."""
    ctx.run("pytest --cov=src --cov-report=term-missing", pty=sys.platform != "win32")


@task(name="test-fast")
def test_fast(ctx: Context) -> None:
    """Run only tests marked as fast."""
    ctx.run("pytest -m fast", pty=sys.platform != "win32")


@task(name="test-unit")
def test_unit(ctx: Context) -> None:
    """Run only unit tests."""
    ctx.run("pytest -m unit", pty=sys.platform != "win32")


@task(name="test-file")
def test_file(ctx: Context, file_path: str) -> None:
    """Run tests from a specific file.

    Args:
        file_path: Path to the test file to run.
    """
    if not file_path:
        print("Error: Please provide a file path.")
        return
    ctx.run(f"pytest {file_path}", pty=sys.platform != "win32")


@task(name="pre-commit-install")
def pre_commit_install(ctx: Context) -> None:
    """Install pre-commit hooks."""
    ctx.run("pre-commit install", pty=sys.platform != "win32")


@task(name="install-editable")
def install_editable(ctx: Context) -> None:
    """Install the package in editable/development mode using UV."""
    ctx.run("uv pip install -e .", pty=sys.platform != "win32")


@task(name="test-mypy")
def test_mypy(ctx: Context) -> None:
    """Run mypy type checking on both src and tests directories."""
    mypy_path = VENV_DIR / "mypy"
    ctx.run(
        f"{mypy_path} --config-file mypy.ini {SRC_DIR}",
        pty=sys.platform != "win32",
    )
