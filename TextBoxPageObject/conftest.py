import pytest
import allure

from selenium import webdriver
from selenium.common.exceptions import WebDriverException


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver is not None:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="Screenshot on failure",
                    attachment_type=allure.attachment_type.PNG
                )

                allure.attach(
                    driver.page_source,
                    name="Page source",
                    attachment_type=allure.attachment_type.HTML
                )

                allure.attach(
                    driver.current_url,
                    name="Current URL",
                    attachment_type=allure.attachment_type.TEXT
                )

            except WebDriverException as error:
                allure.attach(
                    str(error),
                    name="Attachment error",
                    attachment_type=allure.attachment_type.TEXT
                )


@pytest.fixture(scope="function")
def driver():
    with allure.step("Start Chrome browser"):
        browser = webdriver.Chrome()

    try:
        browser.maximize_window()
        browser.implicitly_wait(5)

        allure.dynamic.parameter(
            "Browser",
            browser.capabilities.get("browserName")
        )

        allure.dynamic.parameter(
            "Browser version",
            browser.capabilities.get("browserVersion")
        )

        yield browser

    finally:
        with allure.step("Close browser"):
            browser.quit()
