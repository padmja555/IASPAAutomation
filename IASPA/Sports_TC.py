from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait

class IASPASportsPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def test_IASPA_Sports_Submenu_TC(self):
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        sports_Locator=self.driver.find_element(By.XPATH, "//p[@id='comp-kdmwbi604label']")
                                                #"//p[text()='Sports']")

        time.sleep(3)
        print('culture.innerHTML:', sports_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(sports_Locator)
        actions.perform()
        print('**********************Sports click is complete **************' )
        '''
        time.sleep(5)
        sports_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi604label']"))
        '''
        time.sleep(10)

        Blog_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,
                                                                          #"//p[text()='Blog']"))
                            "//p[@id='comp-kdmwbi60moreContainer0label']"))
        Blog_Locator.click()
        print('**********************Block click is complete **************' )

        time.sleep(10)
        actions=ActionChains(self.driver)
        actions.move_to_element(sports_Locator)
        actions.perform()
        print('culture.innerHTML:', sports_Locator.get_attribute("href"))

        Gallery_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,
                                                                          #"//p[@id='comp-kdmwbi60moreContainer1label']"))
                                                                          "//p[text()='Gallery']"))
        Gallery_Locator.click()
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
