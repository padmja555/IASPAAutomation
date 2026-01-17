from selenium.common import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class IASPAlogoutPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()

    def test_IASPA_More_Submenu_TC(self):
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[@class='YT_9QV']").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//*[@id='SM_ROOT_COMP663']/div[1]/div[1]/button").click()
                                 #"//button[contains(text(),'Log In')]").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH,"//*[@id='switchToEmailLink_SM_ROOT_COMP664']/button").click()
                                       #"//span[normalize-space()='Log in with Email']").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//input[@type='email']").send_keys("pamidi2021@yahoo.com")
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//input[@type='password']").send_keys("Sambrajyam$123")
        self.driver.find_element(By.XPATH, "//span[@class='M3I7Z2 wixui-button__label'][normalize-space()='Log In']").click()
        time.sleep(5)
        self.driver.find_element(By.XPATH, "//div[@class='GVjl6y']//*[name()='svg']").click()
        self.driver.find_element(By.XPATH, "//span[normalize-space()='Log Out']").click()

        result = self.driver.find_element(By.XPATH, "//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text']//span[@class='wixui-rich-text__text'][normalize-space()='IASPA']")
        print("Result value:" + result.text)

        if (result.text == "IASPA"):
            #print("\n Inside if:" + result.text)
            print("Login into IASPA")
            self.assertTrue("Sucessfuly Login into IASPA Account page ", True)
        else:
            print("\n Inside else:" + result.text)
            self.assertFalse("Failed to  Login into IASPA ", False)
            #self.assertTrue("Failed to  Login into IASPA Workspace ", False)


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