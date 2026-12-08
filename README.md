# QA Guru Homework

Домашнее задание: тесты открытия сайтов Selenium и GitHub,
а также пример отформатированных функций в `main.py`.

## Установка

`python -m pip install -r requirements.txt`

## Запуск тестов

`python -m pytest`

## Запуск примера

`python main.py`

## Homework 6.3 — Advanced Pytest and Allure

### Implemented features

- Pytest fixtures, parametrization and markers
- Allure reports, steps, labels and attachments
- Selenium Page Object and Page Factory integration
- Screenshots, page source and URL on test failure
- Code coverage with pytest-cov
- BDD scenarios with pytest-bdd
- Unit testing with unittest
- Mocking with pytest-mock and unittest.mock

### Run homework tests

    python -m pytest pytest_examples_3/ -v

### Generate Allure results

    python -m pytest pytest_examples_3/ --alluredir=pytest_examples_3/allure-results --clean-alluredir

### Open Allure report

    allure serve pytest_examples_3/allure-results

### Detailed documentation

See [Homework 6.3 README](pytest_examples_3/README.md).

### Final test results

- Total: 83 tests
- Passed: 73
- Xfailed: 9
- Skipped: 1
- Failed: 0
- Execution time: 239.99 seconds

Known application behavior is documented using xfail markers.
