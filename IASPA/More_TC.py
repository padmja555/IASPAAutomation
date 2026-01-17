from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait


class MorePageTest(unittest.TestCase):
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
        More_Locator=self.driver.find_element(By.XPATH, "//p[@id='comp-kdmwbi60__more__label']")
        time.sleep(3)
        print('More.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        print('**********************More click is complete **************')
        time.sleep(3)
        print('More.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        Membership_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer0label']"))
        Membership_Locator.click()
        time.sleep(5)
        self.driver.find_element(By.XPATH, "//div[@title='Back to site']//*[name()='svg']").click()
        print('**********************Membership  click is complete **************' )
        time.sleep(3)
        More_Locator=self.driver.find_element(By.XPATH, "//p[@id='comp-kdmwbi60__more__label']")
        time.sleep(3)
        print('culture.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()

        #self.driver.find_element(By.XPATH, "//div[@title='Back to site']//*[name()='svg']").click()
        shop_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer1label']"))
        shop_Locator.click()
        print('**********************shop link click is complete **************' )
        time.sleep(3)
        print('shop.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        faq_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer2label']"))
        faq_Locator.click()
        print('**********************Faq link click is complete **************' )
        time.sleep(6)
        print('faq.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        memberexperence_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer3label']"))

        memberexperence_Locator.click()                                                                   #"//wix-dropdown-menu/nav/ul/li[6]/a/div/div/p"))
        print('**********************Memberexperience link click is complete **************' )
        time.sleep(6)
        print('memberexperience.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        MemberActivities_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,
                                                                                "//p[@id='comp-kdmwbi60moreContainer3label']"))
        MemberActivities_Locator.click()
        print('********************** MemberActivities link click is complete **************' )
        time.sleep(6)
        print('memberexperience.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        acad_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,
                                                                                #"//p[text()='Contact']"))
                                                                                "//p[@id='comp-kdmwbi60moreContainer5label']"))

        acad_Locator.click()
        print('********************** acad link click is complete **************' )
        time.sleep(6)
        print('memberexperience.innerHTML:', More_Locator.get_attribute("href"))
        actions=ActionChains(self.driver)
        actions.move_to_element(More_Locator)
        actions.perform()
        contact_Locator=WebDriverWait(self.driver,10).\
                            until(lambda driver :self.driver.find_element(By.XPATH,"//p[@id='comp-kdmwbi60moreContainer6label']"))
                                                                                #"//p[@id='comp-kdmwbi60moreContainer6label']"))
        #"//p[text()='Member's experience']
        contact_Locator.click()
        print('********************** Contact link click is complete **************' )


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