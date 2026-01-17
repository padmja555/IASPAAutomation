from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from pathvalidate import sanitize_filename

class IASPAAboutPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()

    def test_AboutPage(self):
        self.driver.get(self.ISAPAURL)
        print("IASPAURL:", self.ISAPAURL)
        self.driver.find_element(By.XPATH, "//wix-dropdown-menu/nav/ul/li[2]/a/div/div/p").click()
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

