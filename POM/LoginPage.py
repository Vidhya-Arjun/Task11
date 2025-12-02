from selenium.webdriver.common.by import By


class LoginPage:

    #Locators
    firstpage_loginbtn = "//a[@id = 'login-btn']"
    UsernameInput = "email"
    PasswordInput = "password"
    login_btn = "//a[@class='btn login-btn']"

    def __init__(self, driver):
        self.driver = driver

    def EntryPagelogin(self):
        return self.driver.find_element(By.XPATH,self.firstpage_loginbtn)

    def getCurrentUrl(self):
        return self.driver.current_url

    def getUsername(self):
       return self.driver.find_element(By.ID,self.UsernameInput)

    def getPassword(self):
        return self.driver.find_element(By.ID,self.PasswordInput)

    def getUsernamefield(self):
       element = self.getUsername()
       return element.is_displayed() and element.is_enabled()

    def getPasswordfield(self):
        element = self.getPassword()
        return element.is_displayed() and element.is_enabled()

    def pass_username(self,username):
        element = self.getUsername()
        return element.send_keys(username)


    def pass_password(self,password):
        element = self.getPassword()
        return element.send_keys(password)


    def getLoginBtn(self):
            return self.driver.find_element(By.XPATH,self.login_btn)

    def messageforloginissue(self):
        return self.driver.find_element(By.XPATH,("//div[@id='passwordGroup']//div[@class='invalid-feedback']")).text







