BASE_URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def test_login_success(driver):
    driver.get(BASE_URL)
    user = driver.find_element("id", "user-name")
    pwd = driver.find_element("id", "password")
    btn = driver.find_element("id", "login-button")

    user.clear(); user.send_keys(USERNAME)
    pwd.clear(); pwd.send_keys(PASSWORD)
    btn.click()

    assert "inventory" in driver.current_url.lower()
    title = driver.find_element("css selector", ".title")
    assert title.is_displayed()
    assert "Products" in title.text

def test_login_invalid_credentials(driver):
    driver.get("https://www.saucedemo.com/")
    driver.find_element("id","user-name").send_keys("locked_out_user")
    driver.find_element("id","password").send_keys("wrong_pass")
    driver.find_element("id","login-button").click()
    err = driver.find_element("css selector",".error-message-container")
    assert err.is_displayed()
