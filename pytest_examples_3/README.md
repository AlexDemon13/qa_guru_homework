# Homework 6.3 — Advanced Pytest and Allure

## Technologies

- Python 3.13
- Pytest
- Allure
- Selenium
- Pytest-cov
- Pytest-bdd
- Pytest-mock
- Unittest
- Requests

## Project structure

- allure_example/ — Allure reporting and login tests
- coverage_example/ — calculator tests and code coverage
- bdd_example/ — BDD login scenarios
- unittest_example/ — user service unit tests
- mock_example/ — HTTP request mocking

## Installation

    python -m pip install -r requirements.txt

## Run tests

    python -m pytest pytest_examples_3/ -v

## Allure report

    python -m pytest pytest_examples_3/ --alluredir=pytest_examples_3/allure-results --clean-alluredir
    allure serve pytest_examples_3/allure-results

## Test results

| Module | Passed | Skipped |
|---|---:|---:|
| Allure example | 8 | 2 |
| Coverage | 7 | 0 |
| BDD | 3 | 0 |
| Unittest | 7 | 0 |
| Mock | 6 | 0 |
| Total | 31 | 2 |

Calculator statement coverage: 100%.
Calculator branch coverage: 100%.

## Selenium integration

Allure steps and failure attachments were added to
Page Object and Page Factory implementations.

Attachments include screenshots, page source and current URL.

Smoke tests: 10 passed.

Full regression: 42 passed, 8 xfailed.
Expected failures are documented with strict xfail markers.

## Git

Generated reports, cache files and virtual environments
are excluded from version control.
