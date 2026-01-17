from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class SignupPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def test_IASPA_Signup_TC(self):
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[@class='YT_9QV']").click()
        time.sleep(5)
        #self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign up with Google']").click()

        gogglelink = Keys.CONTROL+ Keys.RETURN
        self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign up with Google']").send_keys(gogglelink)
        #self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign up with Google']").click()
        #self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign up with email']").click()
        time.sleep(3)
        #self.driver.find_element(By.XPATH, "//form/div[1]/div[1]//input").send_keys("pamidi2021@yahoo.com")
        self.driver.find_element(By.XPATH, "//*[@id='identifierId']").send_keys("padmavathi555divyakolu@gmail.com")

        self.driver.find_element(By.XPATH, "//form/div[1]/div[2]//input").send_keys("Sambrajyam$123")
        time.sleep(5)
        self.driver.find_element(By.XPATH,"//div[@class='recaptcha-checkbox-border']").click()
                                       #"//label[@id='recaptcha-anchor-label']").click()
                                       #"/html/body/div[2]/div[3]/div[1]/div/div").click()
                                       #"//div[@class='recaptcha-checkbox-border']").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign Up']").click()

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        # print(screenShotName + ",Name:" + self._testMethodName)
        self.driver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        #self.driver.close()
        #self.driver.quit()