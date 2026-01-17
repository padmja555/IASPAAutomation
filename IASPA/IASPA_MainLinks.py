import requests
from pathvalidate import sanitize_filename
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import unittest
from Utilis.CommonDriver import CommonDriver
import time


class IASPAMainPagesTest1(unittest.TestCase):
    SCREENSHOT_PATH = '..Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    #"https://iaspahebron.wixsite.com/website/about"

    #ISAPAURL = cfg.get("ISAPAURL")

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()

    def test_IASPA_HomePage_Calender_TC(self):
        print("self.ISAPAURL:", self.ISAPAURL)
        self.driver.get(self.ISAPAURL)
        homeMenu = self.driver.find_element(By.ID, "comp-kdmwbi60itemsContainer").click()
        time.sleep(3)

        hyperLinkList = self.driver.find_elements(By.XPATH, "//a[@href]")
        for mylink in hyperLinkList:
            myHrefvalue = mylink.get_attribute("href");
            print("clicking on hyperlink", mylink.text, myHrefvalue)
            if ("calendar" in myHrefvalue):
                # mylink.click()
                self.driver.execute_script("arguments[0].click();", mylink)
                time.sleep(13)
                print("completed clicking on it")
                break

    def test_IASPA_Academics_STEM_TC(self):
        print("self.ISAPAURL:", self.ISAPAURL)
        self.driver.get(self.ISAPAURL)
        homeMenu = self.driver.find_element(By.ID, "comp-kdmwbi60itemsContainer").click()
        time.sleep(3)

        hyperLinkList = self.driver.find_elements(By.XPATH, "//a[@href]")
        for mylink in hyperLinkList:
            myHrefvalue = mylink.get_attribute("href");
            print("clicking on hyperlink", mylink.text, myHrefvalue)
            # if("stem" in myHrefvalue):
            self.driver.execute_script("arguments[0].click();", mylink)
            time.sleep(13)
            print("completed clicking on it")
            # break

    def test_IASPA_Academics_Submenu_TC(self):
        self.driver.get(self.ISAPAURL)
        homeMenu = self.driver.find_element(By.ID, "comp-kdmwbi60itemsContainer")
        time.sleep(3)

        html_list = self.driver.find_elements(By.XPATH, "//ul/li/a")
        for element_to_select in html_list:
            print('item.innerHTML:', element_to_select.get_attribute("href"))
            action = ActionChains(self.driver)
            action.move_to_element(homeMenu).click_and_hold().move_to_element(element_to_select).click().perform()

            time.sleep(2)
            print('##################')
            # Get text from all elements
            web_elements = self.driver.find_elements(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li")
            # Print text
            for ele in web_elements:
                print('ele.text:', ele.text)
                print('ele.innerHTML:', ele.get_attribute("innerHTML"))
                print(ele.get_attribute("href"))
                subEleList = ele.find_elements(By.TAG_NAME, "li")
                for subEleItem in subEleList:
                    print('$$$$$$$$$$$')
                    print('subEleItem.innerHTML:', subEleItem.get_attribute("innerHTML"))

                    # print(subEleItem.get_attribute("href"))

    @classmethod
    def tearDownClass(cls):
        cls.driver.close()
        cls.driver.quit()
        print("existing from teardownClass method")


if __name__ == "__main__":
    unittest.main(verbosity=2)

