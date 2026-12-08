import time
import pytest
import allure

from TextBoxPageObjectWithPageFactory.text_box_page_pf import TextBoxPage

# TODO: Запустить все тесты без использования PageFactory и с использованием, сравнить количество пройденных и падений, сравнить ошибки при падениях
# TODO: Если количество падений разное - найти ответ почему? ну или задать вопрос сперва Алексу, а потом и лектору :)

# 1. Создание виртуального окружения
#python -m venv venv

# 1.5 Если не отработал пункт 2 под Windows
# PowerShell: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 2. Активация (Для Windows)
#venv\Scripts\activate
# 2. Активация (Для macOS/Linux)
#source venv/bin/activate

# 3. Установка зависимостей
#pip install -r requirements.txt

# 4. Запуск всех тестов
#pytest -v test_text_box.py

# 4. Запуск конкретного параметризованного метода (TestSuite)
#pytest -v test_text_box.py::test_empty_form_submission

# 4. Запуск конкретного тест-кейса из параметризованного набора
#pytest test_text_box.py::test_positive_form_submission[John Doe-john@example.com-123 Elm St-456 Oak St] -v

# TODO: как улучшить проверки в существующих тестах с предлагаемыми данными?
# --- 1. Позитивные сценарии (Валидные данные) ---
@pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
    ("John Doe", "john@example.com", "123 Elm St", "456 Oak St"),                      # Стандартный кейс
    ("Иван Иванов", "ivan@mail.ru", "ул. Ленина, д. 1", "ул. Пушкина, д. 2"),          # Кириллица
    ("A", "a@b.cc", "B", "C"),                                                         # Минимальная длина строк
    ("Name-With Dash", "dash@email.co.uk", "Addr 1/2", "Addr 3 & 4"),                  # Спецсимволы в полях
    ("   John   ", "spaces@test.com", "  Street 1  ", "  Street 2  "),                 # Строки с пробелами
])

@allure.epic("Web UI")
@allure.feature("Text Box")
@allure.story("Positive form submission")
@allure.title("Submit form with valid data")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.positive
@pytest.mark.smoke

def test_positive_form_submission(driver, name, email, cur_addr, perm_addr):
    #page = TextBoxPage(driver).open() # TODO: Мы еще поговорим о таком варианте реализации
    
    page = TextBoxPage(driver)
    page.open()
    page.fill_form(name, email, cur_addr, perm_addr)
    page.submit()    
    output = page.get_output_data()

    # TODO: Мы еще поговорим о таком варианте реализации
    # Fluent Interface Impl:
    #output = page.fill_form(name, email, cur_addr, perm_addr).submit().get_output_data()

    # Fluent Interface Impl (Java, C#, C++ style):
    #output = page.fill_form(name, email, cur_addr, perm_addr)
    #                .submit()
    #                .get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, "Блок с результатами не отобразился"
    assert output["name"] == name.strip()
    assert output["email"] == email.strip()
    assert output["cur_addr"] == cur_addr.strip()
    assert output["perm_addr"] == perm_addr.strip()


# --- 2. Частичное заполнение обязательных/необязательных полей ---
@pytest.mark.parametrize("name, email, cur_addr, perm_addr", [
    ("Only Name", "", "", ""),
    ("", "only@email.com", "", ""),
    ("", "", "Only Current Address", ""),
    ("", "", "", "Only Permanent Address"),
    ("Name & Email", "name_email@test.com", "", ""),
])

@allure.epic("Web UI")
@allure.feature("Text Box")
@allure.story("Partial form submission")
@allure.title("Submit partially completed form")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.positive

def test_partial_form_submission(driver, name, email, cur_addr, perm_addr):
    page = TextBoxPage(driver)
    page.open()
    page.fill_form(name, email, cur_addr, perm_addr)
    page.submit()    
    output = page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, "Форма должна отправляться при частичном заполнении"
    assert output == {
        "name": name,
        "email": email,
        "cur_addr": cur_addr,
        "perm_addr": perm_addr,
    }


# --- 3. Негативные сценарии (Невалидный Email) ---
@pytest.mark.parametrize("invalid_email", [
    "plainaddress",
    "@no-local-part.com",
    pytest.param(
        "john.doe@com",
        marks=pytest.mark.xfail(
            reason="Email without domain dot is accepted",
            strict=True,
            raises=AssertionError
        )
    ),
    pytest.param(
        "john@missing-dot",
        marks=pytest.mark.xfail(
            reason="Email without domain dot is accepted",
            strict=True,
            raises=AssertionError
        )
    ),
    "john@@example.com",
    "john@example..com",
])

@allure.epic("Web UI")
@allure.feature("Text Box")
@allure.story("Email validation")
@allure.title("Validate invalid email: {invalid_email}")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.negative

def test_invalid_email_validation(driver, invalid_email):
    page = TextBoxPage(driver)
    page.open()
    page.fill_form(name="Test", email=invalid_email)
    page.submit()
    
    # Ожидаем, что блок вывода не появился ИЛИ поле подсвечено ошибкой
    output = page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is None or page.is_email_error_present(), f"Email '{invalid_email}' не должен быть принят системой"


# --- 4. Граничные значения и нагрузка на длину полей (Длинные строки) ---
@pytest.mark.parametrize("field_type, long_string", [
    ("name", "A" * 1000),                             # Экстремально длинное имя
    ("email", f"{'b' * 64}@example.com"),             # Максимальная длина локальной части email
    ("cur_addr", "Current " * 200),                   # Длинный адрес (проверка на переполнение)
    ("perm_addr", "Permanent " * 200)                 # Длинный адрес
])

@allure.epic("Web UI")
@allure.feature("Text Box")
@allure.story("Boundary values")
@allure.title("Validate long input in {field_type}")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.boundary

def test_long_input_fields(driver, field_type, long_string):
    page = TextBoxPage(driver).open()

    data = {field_type: long_string}
    page.fill_form(**data)
        
    page.submit()
    output = page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, f"Форма не справилась с длинной строкой в поле {field_type}"

    assert output[field_type] == long_string.strip(), (
        f"Данные в поле {field_type} изменились или обрезались"
    )

# --- 5. Безопасность и спец-инъекции (XSS, SQLi, Эмодзи) ---
@pytest.mark.parametrize("security_payload", [
    pytest.param(
        "<script>alert('xss')</script>",
        marks=pytest.mark.xfail(
            reason="Script tag is inserted into DOM instead of plain text",
            strict=True,
            raises=AssertionError
        )
    ),
    "1' OR '1'='1",
    ":):):):))))::;)",
    pytest.param(
        "<div>HTML injection</div>",
        marks=pytest.mark.xfail(
            reason="Confirmed HTML injection in output block",
            strict=True,
            raises=AssertionError
        )
    ),
])

@allure.epic("Web UI")
@allure.feature("Text Box")
@allure.story("Security validation")
@allure.title("Validate special input")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.security

def test_security_and_special_inputs(driver, security_payload):
    page = TextBoxPage(driver).open()
    # Заполняем все поля потенциально опасным контентом
    page.fill_form(name=security_payload, cur_addr=security_payload, perm_addr=security_payload)
    page.submit()    
    output = page.get_output_data()

    time.sleep(3) # tmp solution

    assert output is not None, "Форма упала при вводе спецсимволов/инъекций"
    # Текст должен отобразиться строго как строка, а не выполниться кодом
    assert output["name"] == security_payload
    assert output["cur_addr"] == security_payload
    assert output["perm_addr"] == security_payload
    assert output["email"] == ""

# --- 6. Пустая форма ---
@allure.epic("Web UI")
@allure.feature("Text Box")
@allure.story("Empty form")
@allure.title("Submit empty form")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.boundary

def test_empty_form_submission(driver):
    page = TextBoxPage(driver).open()
    page.submit()    
    output = page.get_output_data()

    time.sleep(3) # tmp solution

    # Зависит от требований: либо форма не отправляется (None), либо пустые строки
    if output is not None:
        assert output["name"] == ""
        assert output["email"] == ""
