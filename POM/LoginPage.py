from selenium.webdriver.common.by import By


class LoginPage:

    #Locators
    firstpage_loginbtn = "//a[@id = 'login-btn']"
    UsernameInput = "email"
    PasswordInput = "password"
    login_btn = "//a[@class='btn login-btn']"

    def __init__(self, driver):
        self.driver = driver
    def loginbtnclick(self):
        self.driver.find_element(By.XPATH,self.firstpage_loginbtn).click()
    def getCurrentUrl(self):
        return self.driver.current_url
    def getUsername(self,username):
        self.driver.find_element(By.ID,self.UsernameInput).send_keys(username)
    def getPassword(self,password):
        self.driver.find_element(By.ID,self.PasswordInput).send_keys(password)
    def getLoginBtn(self):
        self.driver.find_element(By.XPATH,self.login_btn).click()
    # def messageforloginissue(self):
    #     return self.driver.find_element(BY.XPATH,"(//div[@class='invalid-feedback'])[2]").text






