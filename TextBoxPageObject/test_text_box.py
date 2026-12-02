
import pytest


pytestmark = pytest.mark.regression


# 1. Positive scenarios
@pytest.mark.smoke
@pytest.mark.positive
@pytest.mark.parametrize(
    "name, email, cur_addr, perm_addr",
    [
        ("John Doe", "john@example.com", "123 Elm St", "456 Oak St"),
        ("Иван Иванов", "ivan@mail.ru", "ул. Ленина, д. 1", "ул. Пушкина, д. 2"),
        ("A", "a@b.cc", "B", "C"),
        ("Name-With Dash", "dash@email.co.uk", "Addr 1/2", "Addr 3 & 4"),
        ("   John   ", "spaces@test.com", "  Street 1  ", "  Street 2  "),
        ("John Doe", "john.doe@com", "Street 1", "Street 2"),
        ("John Doe", "john@missing-dot", "Street 1", "Street 2"),
    ],
    ids=[
        "standard",
        "cyrillic",
        "minimum_length",
        "special_characters",
        "whitespace",
        "email_short_domain",
        "email_without_dot",
    ],
)
def test_positive_form_submission(page, name, email, cur_addr, perm_addr):
    output = (
        page.fill_form(name, email, cur_addr, perm_addr)
        .submit()
        .get_output_data()
    )

    assert output is not None, "Output block is not displayed"

    expected_output = {
        "name": name.strip(),
        "email": email.strip(),
        "cur_addr": cur_addr.strip(),
        "perm_addr": perm_addr.strip(),
    }

    assert output == expected_output


# 2. Partial form submission
@pytest.mark.positive
@pytest.mark.parametrize(
    "name, email, cur_addr, perm_addr",
    [
        ("Only Name", "", "", ""),
        ("", "only@email.com", "", ""),
        ("", "", "Only Current Address", ""),
        ("", "", "", "Only Permanent Address"),
        ("Name & Email", "name_email@test.com", "", ""),
    ],
    ids=[
        "only_name",
        "only_email",
        "only_current_address",
        "only_permanent_address",
        "name_and_email",
    ],
)
def test_partial_form_submission(page, name, email, cur_addr, perm_addr):
    output = (
        page.fill_form(name, email, cur_addr, perm_addr)
        .submit()
        .get_output_data()
    )

    assert output is not None

    assert output == {
        "name": name,
        "email": email,
        "cur_addr": cur_addr,
        "perm_addr": perm_addr,
    }


# 3. Negative email validation
@pytest.mark.negative
@pytest.mark.parametrize(
    "invalid_email",
    [
        "plainaddress",
        "@no-local-part.com",
        "john@@example.com",
        "john@example..com",
    ],
    ids=[
        "plain_address",
        "missing_local_part",
        "double_at",
        "double_dot",
    ],
)
def test_invalid_email_validation(page, invalid_email):
    page.fill_form(name="Test", email=invalid_email).submit()

    output = page.get_output_data()

    assert output is None or page.is_email_error_present(), (
        f"Invalid email '{invalid_email}' was accepted"
    )


# 4. Boundary values
@pytest.mark.boundary
@pytest.mark.parametrize(
    "field_type, long_string",
    [
        ("name", "A" * 1000),
        ("email", f"{'b' * 64}@example.com"),
        ("cur_addr", "Current " * 200),
        ("perm_addr", "Permanent " * 200),
    ],
    ids=[
        "long_name",
        "long_email",
        "long_current_address",
        "long_permanent_address",
    ],
)
def test_long_input_fields(page, field_type, long_string):
    data = {field_type: long_string}

    output = (
        page.fill_form(**data)
        .submit()
        .get_output_data()
    )

    assert output is not None
    assert output[field_type] == long_string.strip()


# 5. Security and special inputs
@pytest.mark.security
@pytest.mark.parametrize(
    "security_payload",
    [
        pytest.param(
            "<script>alert('xss')</script>",
            marks=pytest.mark.xfail(
                reason="Known script markup rendering defect",
                strict=True,
                raises=AssertionError,
            ),
            id="xss",
        ),
        pytest.param("1' OR '1'='1", id="sql_injection"),
        pytest.param(":):):):))))::;)", id="special_symbols"),
        pytest.param(
            "<div>HTML injection</div>",
            marks=pytest.mark.xfail(
                reason="Known HTML rendering defect",
                strict=True,
                raises=AssertionError,
            ),
            id="html_injection",
        ),
    ],
)
def test_security_and_special_inputs(page, security_payload):
    output = (
        page.fill_form(
            name=security_payload,
            cur_addr=security_payload,
            perm_addr=security_payload,
        )
        .submit()
        .get_output_data()
    )

    assert output is not None
    assert output["name"] == security_payload
    assert output["cur_addr"] == security_payload
    assert output["perm_addr"] == security_payload
    assert output["email"] == ""


# 6. Empty form
@pytest.mark.negative
def test_empty_form_submission(page):
    output = page.submit().get_output_data()

    if output is not None:
        assert output["name"] == ""
        assert output["email"] == ""


# 7. Fixture parametrization
@pytest.mark.positive
def test_valid_name_fixture(page, valid_name):
    output = (
        page.fill_form(name=valid_name)
        .submit()
        .get_output_data()
    )

    assert output is not None
    assert output["name"] == valid_name


# 8. Indirect parametrization
@pytest.mark.positive
@pytest.mark.parametrize(
    "form_data",
    [
        {
            "name": "Alex",
            "email": "alex@example.com",
            "cur_addr": "Street 1",
            "perm_addr": "Street 2",
        },
        {
            "name": "Anna",
            "email": "anna@example.com",
            "cur_addr": "Address 1",
            "perm_addr": "Address 2",
        },
    ],
    indirect=True,
    ids=["user_alex", "user_anna"],
)
def test_indirect_form_submission(page, form_data):
    output = (
        page.fill_form(**form_data)
        .submit()
        .get_output_data()
    )

    assert output is not None
    assert output == form_data


# 9. Usefixtures
@pytest.mark.smoke
@pytest.mark.usefixtures("page")
def test_page_is_available(driver):
    assert "Text Box" in driver.find_element(
        "tag name", "body"
    ).text


# 10. Skip demonstration
@pytest.mark.skip(reason="Form reset functionality is not implemented")
def test_reset_form():
    pass
