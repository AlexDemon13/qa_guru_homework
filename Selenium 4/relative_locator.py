from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.relative_locator import locate_with
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_relative_locators():
    driver = webdriver.Chrome()

    try:
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
        driver.maximize_window()

        wait = WebDriverWait(driver, 10)

        # 1. Поиск элемента справа
        full_name_label = wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, "//label[text()='Full Name']")
            )
        )

        full_name_input = driver.find_element(
            locate_with(By.TAG_NAME, "input").to_right_of(full_name_label)
        )

        full_name_input.send_keys("Ivan Ivanov")

        # 2. Поиск элемента снизу
        email_input = driver.find_element(
            locate_with(By.TAG_NAME, "input").below(full_name_input)
        )

        email_input.send_keys("ivan@example.com")

        # 3. Поиск элемента слева
        name_label = driver.find_element(
            locate_with(By.TAG_NAME, "label").to_left_of(full_name_input)
        )

        assert name_label.text == "Full Name"

        # 4. Поиск элемента сверху
        input_above_email = driver.find_element(
            locate_with(By.TAG_NAME, "input").above(email_input)
        )

        assert input_above_email.get_property("value") == "Ivan Ivanov"

        # 5. Поиск элемента рядом
        label_element = driver.find_element(
            By.XPATH, "//label[text()='Current Address']"
        )

        address_textarea = driver.find_element(
            locate_with(By.TAG_NAME, "textarea").near(label_element, 300)
        )

        address_textarea.send_keys("г. Минск, ул. Академическая")

        # Итоговые проверки
        assert full_name_input.get_property("id") == "userName"
        assert email_input.get_property("id") == "userEmail"
        assert address_textarea.get_property("id") == "currentAddress"

        assert full_name_input.get_property("value") == "Ivan Ivanov"
        assert email_input.get_property("value") == "ivan@example.com"
        assert address_textarea.get_property("value") == "г. Минск, ул. Академическая"

    finally:
        driver.quit()