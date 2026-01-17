from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait

class AcdemicPageTest1(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def test_IASPA_Academics_Submenu_TC(self):
        self.driver.get(self.ISAPAURL)
        element=self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a")
                                               #"//p[text()='Academics']")
        actions=ActionChains(self.driver)
        actions.move_to_element(element)
        actions.perform()
        print('acadamics.innerHTML:', element.get_attribute("href"))


        #act.move_to_element(Academaic).click().move_to_element(Stem).perform()
    def test_IASPA_Academics_Submenu1_TC(self):
        print('Entered inside test_IASPA_Academics_Submenu_TC:')
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        #acadamics_Locator = self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a")
        time.sleep(3)
        acadamics_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        print('***********************Acadamics click is complete **************' )
        time.sleep(3)
        acadamics_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        acadamics_subdstemElement=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//p[text()='STEM']") )
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[1]/a"))
        acadamics_subdstemElement.click()
        print('***********************STEM click is complete **************' )
        time.sleep(10)
        acadamics_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()
        acadamic_Humanities=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer1label']"))
                                                                                #"//ul[@id='comp-kdmwbi60itemsContainer']/li[2]/a"))
        acadamic_Humanities.click()
        print('***********************Humanities click is complete **************')
        time.sleep(10)
        acadamics_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,
                                                                                "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        acadamic_ypl = WebDriverWait(self.driver, 10). \
                            until(lambda driver: self.driver.find_element(By.XPATH, "//p[@id='comp-kdmwbi60moreContainer2label']"))
        acadamic_ypl.click()
        print('***********************YPL click is complete **************' )
        time.sleep(10)
        acadamics_Locator = WebDriverWait(self.driver, 10). \
                            until(lambda driver: self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()
        acadamic_ExtraActivities = WebDriverWait(self.driver, 10). \
                            until(lambda driver: self.driver.find_element(By.XPATH,
                                                                          "//p[@id='comp-kdmwbi60moreContainer3label']"))
                                                                               # "//p[text()='Extracurricular Activities']"))
        acadamic_ExtraActivities.click()
        print('***********************ExtraActivities click is complete **************' )
        time.sleep(15)
        acadamics_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        #print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        acadamic_OtherResources = WebDriverWait(self.driver, 10). \
                            until(lambda driver: self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer4label']"))
                                                                          #"//p[text()='Other Resources']"))
        acadamic_OtherResources.click()
        print('***********************OtherResources click is complete **************' )

        def tearDown(self):
            screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
            # print(screenShotName + ",Name:" + self._testMethodName)
            self.driver.get_screenshot_as_file(screenShotName)
            print("Test Completed")

        @classmethod
        def tearDownClass(self):
            print("inside tearDownClass()-")
            # self.driver.close()
            # self.driver.quit()

if __name__ == "__main__":
    unittest.main(verbosity=2)