import time

from selenium import webdriver
from selenium.webdriver.common.by import By

from POM.LoginPage import LoginPage


def test_validate_login(browser_start):
    driver = browser_start
    driver.get("https://www.guvi.in/")

    login = LoginPage(driver)
    entryloginbutton = login.EntryPagelogin()
    entryloginbutton_url = entryloginbutton.get_attribute("href")
    print(entryloginbutton_url)
    entryloginbutton.click()

    assert entryloginbutton_url == "https://www.guvi.in/sign-in/" ,"incorrect url migration"


def test_validate_usename_field(browser_start):
    driver = browser_start
    driver.get("https://www.guvi.in/sign-in/")
    login = LoginPage(driver)

    assert login.getUsernamefield()  ,"username input is not enabled and visible "
    assert login.getPasswordfield() ,"password input is not enabled and visible "




def test_validate_invalid_loginaction(browser_start):
    driver = browser_start
    login = LoginPage(driver)
    driver.get("https://www.guvi.in/sign-in/")
    login.pass_username("vidhyasarjun@gmail.com")
    login.pass_password("Guvi!2Plat")
    element = login.getLoginBtn()
    element.click()
    assert driver.current_url != "https://www.guvi.in/courses/?current_tab=myCourses", "you are not loggged in Check the login credentials "

def test_invalid_loginactioncheck(browser_start):
    driver = browser_start
    login = LoginPage(driver)
    driver.get("https://www.guvi.in/sign-in/")
    login.pass_username("")
    login.pass_password("")
    login.getLoginBtn().click()
    errormessagecheck = login.messageforloginissue()
    print(errormessagecheck)

    assert errormessagecheck == "Hey, Did you forgot your password? Try again.", "you are not loggged in Check the login credentials "


def test_validate_valid_loginaction(browser_start):
    driver = browser_start
    login = LoginPage(driver)
    driver.get("https://www.guvi.in/sign-in/")
    login.pass_username("vidhyasarjun@gmail.com")
    login.pass_password("Guvi!2Plat")
    login.getLoginBtn().click()
    time.sleep(3)

    assert driver.current_url == "https://www.guvi.in/courses/?current_tab=myCourses", "you are not loggged in Check the login credentials "
















