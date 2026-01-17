from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait

class IASPACulturePageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()

    def test_IASPA_Culture_Submenu_TC(self):
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        culture_Locator=self.driver.find_element(By.XPATH, "//p[@id='comp-kdmwbi603label']")
        time.sleep(3)
        print('culture.innerHTML:', culture_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(culture_Locator)
        actions.perform()

        print('**********************Culture click is complete **************' )
        time.sleep(3)
        events_subElement=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[text()='Events']"))
        events_subElement.click()
        #print('culture.innerHTML:', culture_subElement.get_attribute("href"))
        print('**********************Events click is complete **************' )
        time.sleep(3)
        actions=ActionChains(self.driver)
        actions.move_to_element(culture_Locator)
        actions.perform()
        print('culture.innerHTML:', culture_Locator.get_attribute("href"))

        finearts_subElement=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[text()='Fine Arts']"))
        finearts_subElement.click()
        print('**********************FineArts click is complete **************' )
        time.sleep(5)
        actions=ActionChains(self.driver)
        actions.move_to_element(culture_Locator)
        actions.perform()
        print('culture.innerHTML:', culture_Locator.get_attribute("href"))

        gallery_subElement=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[text()='Gallery']"))
        gallery_subElement.click()
        print('**********************Gallery click is complete **************' )

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        print(screenShotName + ",Name:" + self._testMethodName)
        self.driver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        self.driver.close()
        self.driver.quit()
        print("Test Completed")

if __name__ == "__main__":
    unittest.main(verbosity=2)
