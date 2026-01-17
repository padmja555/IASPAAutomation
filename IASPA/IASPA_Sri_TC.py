from selenium.webdriver.common.by import By
import unittest
from Utilis.CommonDriver import CommonDriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait
from Utilis.CommonUtilis import CommonUtils
import time


class IASPAAllPageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"

    #ISAPAURL = cfg.get("ISAPAURL")

    @classmethod
    def setUpClass(self):
        # create a new Firefox session """
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()

    def test_IASPA_Academics_Submenu_TC(self):
        print('Entered inside test_IASPA_Academics_Submenu_TC:')
        self.chromedriver.get(self.ISAPAURL)

        acadamics_Locator = self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a")
        time.sleep(3)
        print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
        acadamics_Locator.click();
        print('***********************Acadamics click is complete **************' )
        time.sleep(3)
        acadamics_Element=WebDriverWait(self.chromedriver,10).\
                            until(lambda driver :self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))
        html_list = self.chromedriver.find_elements(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/ul/li/a")

        for submenu_item in html_list:
            submenu_sub_item=submenu_item.get_attribute("href")
            print('SubMenu.item.innerHTML:', submenu_item.get_attribute("href"))
            myHrefvalue1=submenu_item.get_attribute("href")
            print("clicking on hyperlink", submenu_item.text, myHrefvalue1)
            #if ("stem" in myHrefvalue1):
            # mylink.click()
            self.chromedriver.execute_script("arguments[0].click();", submenu_item)
            time.sleep(3)
            print("completed clicking on it")
            #break



    @classmethod
    def tearDownClass(cls):
        cls.chromedriver.close()
        cls.chromedriver.quit()
        print("existing from teardownClass method")


if __name__ == "__main__":
    unittest.main(verbosity=2)