import time

from selenium import webdriver
from selenium.webdriver.common.by import By

from POM.LoginPage import LoginPage


def test_validate_login(browser_start):
    driver = browser_start
    driver.get("https://www.guvi.in/")

    login = LoginPage(driver)
    login.loginbtnclick()

    assert driver.current_url == "https://www.guvi.in/sign-in/" ,"incorrect url migration"

def test_validate_invalid_loginaction(browser_start):
    driver = browser_start
    login = LoginPage(driver)
    driver.get("https://www.guvi.in/sign-in/")
    login.getUsername("vidhyasarjun@gmail.com")
    login.getPassword("Gdghaaaaa")
    login.loginbtnclick()
    assert driver.current_url != "https://www.guvi.in/courses/?current_tab=myCourses", "you are not loggged in Check the login credentials "

# def test_invalid_loginactioncheck(browser_start):
#     driver = browser_start
#     login = LoginPage(driver)
#     driver.get("https://www.guvi.in/sign-in/")
#     login.getUsername("")
#     login.getPassword("")
#     login.loginbtnclick()
#     errormessagecheck =
#     print(errormessagecheck)
#     # time.sleep(3)
#     # errormessagecheck = login.messageforloginissue()
#     # print(login.messageforloginissue())
#     # assert errormessagecheck == "Hey, Did you forgot your password? Try again.", "you are not loggged in Check the login credentials "


def test_validate_valid_loginaction(browser_start):
    driver = browser_start
    login = LoginPage(driver)
    driver.get("https://www.guvi.in/sign-in/")
    login.getUsername("vidhyasarjun@gmail.com")
    login.getPassword("Guvi!2Plat")
    login.loginbtnclick()
    time.sleep(3)
    assert driver.current_url == "https://www.guvi.in/courses/?current_tab=myCourses", "you are not loggged in Check the login credentials "
















