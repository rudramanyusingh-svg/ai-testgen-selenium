import pytest


@pytest.mark.selenium
def test_login_happy_path(driver):
    driver.get('https://app.example.com/login')
    driver.find_element('css selector', "input[name='email']").send_keys('user@example.com')
    driver.find_element('css selector', "input[name='password']").send_keys('password123')
    driver.find_element('css selector', "button[type='submit']").click()
    body_text = driver.page_source
    assert 'Dashboard' in body_text
