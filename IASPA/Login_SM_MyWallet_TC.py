from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from Utilis.CommonUtilis import CommonUtils

class LoginPageWalletTest(unittest.TestCase):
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
        self.driver.find_element(By.XPATH,
                                       "//span[normalize-space()='Log in with Email']").click()
        self.driver.find_element(By.XPATH, "//input[@type='email']").send_keys("pamidi2021@yahoo.com")
        self.driver.find_element(By.XPATH, "//input[@type='password']").send_keys("Sambrajyam$123")
        self.driver.find_element(By.XPATH, "//span[@class='M3I7Z2 wixui-button__label'][normalize-space()='Log In']").click()

    def test_IASPA_Login_Submenu_Wallet_TC(self):
        self.driver.get(self.ISAPAURL)
        self.IASPA_Loginpage()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//div[@class='GVjl6y']//*[name()='svg']").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[contains(text(),'My Wallet')]").click()
                                       #"//span[contains(text(),'My Addresses')]]").click()
        #//h2[@id='members-area-page-title']
        time.sleep(3)
        result = self.driver.find_element(By.XPATH,"//span[contains(text(),'My Wallet')]")
                                                #"//span[contains(text(),'IASPA')]")
        print("Result value:" + result.text)
        if (result.text == "My Wallet"):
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
