from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from Utilis.CommonUtilis import CommonUtils


class IASPAAllPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def test_IASPA_Academics_Submenu_TC(self):
        self.chromedriver.get(self.ISAPAURL)

        element = self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a")
        # "//p[text()='Academics']")
        actions = ActionChains(self.chromedriver)
        actions.move_to_element(element)
        actions.perform()
        print('acadamics.innerHTML:', element.get_attribute("href"))

        # act.move_to_element(Academaic).click().move_to_element(Stem).perform()

    def test_IASPA_MainLink_Submenu1_TC(self):
        print('Entered inside test_IASPA_Academics_Submenu_TC:')
        self.chromedriver.get(self.ISAPAURL)

        # acadamics_Locator = self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a")
        time.sleep(3)
        acadamics_Locator = WebDriverWait(self.chromedriver, 10). \
            until(
            lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        # print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions = ActionChains(self.chromedriver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        print('***********************Acadamics click is complete **************')
        time.sleep(3)
        acadamics_subElement = WebDriverWait(self.chromedriver, 10). \
            until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='STEM']"))
        # "//ul[@id='comp-kdmwbi60itemsContainer']/li[1]/a"))
        acadamics_subElement.click()
        print('***********************STEM click is complete **************')
        time.sleep(3)
        acadamic_Humanities = WebDriverWait(self.chromedriver, 10). \
            until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='Humanities']"))
        acadamic_Humanities.click()
        print('***********************Humanities click is complete **************')
        time.sleep(3)
        acadamics_Locator = WebDriverWait(self.chromedriver, 10). \
            until(
            lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

        # print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions = ActionChains(self.chromedriver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        acadamic_ypl = WebDriverWait(self.chromedriver, 10). \
            until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='YPL']"))
        acadamic_ypl.click()
        print('***********************YPL click is complete **************')
        acadamic_ExtraActivities = WebDriverWait(self.chromedriver, 10). \
            until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='Extracurricular Activities']"))
        acadamic_ExtraActivities.click()
        print('***********************ExtraActivities click is complete **************')
        time.sleep(3)
        acadamics_Locator = WebDriverWait(self.chromedriver, 10). \
            until(
            lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a']"))

        # print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        actions = ActionChains(self.chromedriver)
        actions.move_to_element(acadamics_Locator)
        actions.perform()

        acadamic_OtherResources = WebDriverWait(self.chromedriver, 10). \
            until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='Other Resources']"))
        acadamic_OtherResources.click()
        print('***********************OtherResources click is complete **************')

        ''''
        html_list = self.chromedriver.find_elements(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/ul/li/a")

        act=ActionChains(self.chromedriver)
        print("These are submenus")
        act.move_to_element(element).perform()
        print("testing")
        time.sleep(5)
        act.move_to_element(Stem).click()

    '''

    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        # print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        # self.chromedriver.close()
        # self.chromedriver.quit()