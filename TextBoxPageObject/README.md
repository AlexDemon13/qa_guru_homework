# Homework 6.1 — Pytest

## Project description

Selenium UI automation project based on Page Object Model and Pytest.

## Technologies

- Python 3.13
- Pytest 9.1.1
- Selenium WebDriver
- Page Object Model
- Fluent Interface
- unittest.mock
- Git

## Implemented Pytest features

- pytest.ini configuration
- Test Discovery
- Fixtures and conftest.py
- Session and function scopes
- Setup and Teardown
- Autouse fixtures
- Custom markers
- Direct parametrization
- Fixture parametrization
- Indirect parametrization
- Test IDs
- Skip and Xfail
- Usefixtures
- Dependency Injection
- Mock objects
- Exception validation

## Installation

`pip install -r requirements.txt`

## Running tests

| Command | Description |
|---|---|
| `pytest` | Run all project tests |
| `pytest -m smoke` | Run smoke tests |
| `pytest -m negative` | Run negative tests |
| `pytest -m security` | Run security scenarios |
| `pytest -k indirect` | Filter tests by name |
| `pytest --collect-only` | Collect tests |
| `pytest --fixtures` | Display available fixtures |
| `pytest --markers` | Display registered markers |
| `pytest --setup-plan` | Display fixture lifecycle |
| `pytest --durations=10` | Display slowest test phases |
| `pytest -x` | Stop after the first failure |
| `pytest --lf` | Rerun last failed tests |

## Final test results

- Total: 35
- Passed: 32
- Failed: 0
- Xfailed: 2
- Skipped: 1
- Execution time: 50.16 seconds

The expected failures demonstrate known markup rendering issues. The skipped scenario demonstrates the Pytest skip marker.

## Additional practice

Provided Pytest examples were studied and executed separately, including test discovery, fixture scopes, dataclasses, exception validation and parametrization. The intentional failure in pytest_example_02 was preserved for educational purposes.
