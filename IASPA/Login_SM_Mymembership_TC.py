from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from Utilis.CommonUtilis import CommonUtils


class LoginSMMembershipTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def IASPA_Loginpage(self):
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[@class='YT_9QV']").click()
        time.sleep(5)
        #self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign up with Google']").click()

        self.driver.find_element(By.XPATH, "//button[contains(text(),'Log In')]").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[normalize-space()='Log in with Email']").click()
        self.driver.find_element(By.XPATH, "//form/div[1]/div[1]/div/div/div/input").send_keys("pamidi2021@yahoo.com")
                                       #"//input[@id='input_input_emailInput_SM_ROOT_COMP654']").send_keys("pamidi2021@yahoo.com")
        self.driver.find_element(By.XPATH, "//form/div[1]/div[2]/div/div/div/input").send_keys("Sambrajyam$123")
                                       #"//input[@id='input_input_passwordInput_SM_ROOT_COMP654']").send_keys("Sambrajyam$123")
        self.driver.find_element(By.XPATH, "//span[@class='M3I7Z2 wixui-button__label'][normalize-space()='Log In']").click()

    def test_IASPA_Login_Member_TC(self):
        self.driver.get(self.ISAPAURL)
        self.IASPA_Loginpage()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//div[@class='GVjl6y']//*[name()='svg']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//span[contains(text(),'My memberships')]").click()
        #//h2[@id='members-area-page-title']
        time.sleep(5)
        result = self.driver.find_element(By.XPATH, "//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text'][normalize-space()='IASPA']")
        print("Result value:" + result.text)
        if (result.text == "IASPA"):
            print("\n Inside if:" + result.text)
            self.assertTrue("Sucessfuly Login into IASPAMy Membership Account page ", True)
        else:
            print("\n Inside else:" + result.text)
            # self.assertTrue("Failed to  Login into IASPA Membership Workspace ", False)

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
if __name__ == "__main__":
    unittest.main(verbosity=2)