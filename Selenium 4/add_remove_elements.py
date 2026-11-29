import pytest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.mark.parametrize("count", [1, 3, 5])
def test_add_remove_elements(driver, count):
    driver.get("https://the-internet.herokuapp.com/add_remove_elements/")

    wait = WebDriverWait(driver, 10)

    add_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[text()='Add Element']")
        )
    )

    delete_locator = (By.CLASS_NAME, "added-manually")

    # Проверяем исходное состояние
    assert len(driver.find_elements(*delete_locator)) == 0

    # Добавляем элементы
    for i in range(count):
        add_button.click()

    # Ожидаем появления нужного количества элементов
    wait.until(
        lambda d: len(d.find_elements(*delete_locator)) == count
    )

    delete_buttons = driver.find_elements(*delete_locator)

    # Проверяем количество добавленных элементов
    assert len(delete_buttons) == count

    # Удаляем элементы
    for button in delete_buttons:
        button.click()
        wait.until(EC.staleness_of(button))

    # Проверяем, что все элементы удалены
    remaining_buttons = driver.find_elements(*delete_locator)

    assert len(remaining_buttons) == 0