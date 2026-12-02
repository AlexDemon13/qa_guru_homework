import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from text_box_page import TextBoxPage


@pytest.fixture(scope="session")
def base_url():
    return "https://qa-guru.github.io/one-page-form/text-box.html"


@pytest.fixture(scope="function")
def driver():
    options = Options()
    options.add_argument("--window-size=1920,1080")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(5)

    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture(scope="function")
def page(driver, base_url):
    text_box_page = TextBoxPage(driver)
    text_box_page.URL = base_url
    return text_box_page.open()


@pytest.fixture(scope="function", autouse=True)
def test_lifecycle():
    print("\nTest started")
    yield
    print("\nTest finished")


@pytest.fixture(params=[
    "John Doe",
    "Иван Иванов",
    "A"
])
def valid_name(request):
    return request.param


@pytest.fixture
def form_data(request):
    return request.param