from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_drag_and_drop():
    driver = webdriver.Chrome()

    try:
        driver.get("https://the-internet.herokuapp.com/drag_and_drop")
        driver.maximize_window()

        wait = WebDriverWait(driver, 10)

        source_element = wait.until(
            EC.visibility_of_element_located((By.ID, "column-a"))
        )

        target_element = wait.until(
            EC.visibility_of_element_located((By.ID, "column-b"))
        )

        assert source_element.text == "A"
        assert target_element.text == "B"

        ActionChains(driver).drag_and_drop(
            source_element, target_element
        ).perform()

        wait.until(
            EC.text_to_be_present_in_element((By.ID, "column-a"), "B")
        )

        assert source_element.text == "B"
        assert target_element.text == "A"

    finally:
        driver.quit()