from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class IASPAHomePageTest(unittest.TestCase):
    SCREENSHOT_PATH = '../Reports/images/'
    ISAPAURL = "https://mieedforall.wixsite.com/home"
    linksDict = {
    }

    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.chromedriver = CommonDriver().getDriver()
    '''
    def test_Homepage_Event(self):
        self.chromedriver.get(self.IASPAHOMEPAGE)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")

        #self.chromedriver.find_element(By.XPATH,"//p[@id='comp-kdmwbi600label']").click()
                                       #"//header//wix-dropdown-menu//nav/ul/li[1]//a//p").click()
        myCount = 0;
        for mylink in hyperLinkList:
            myCount += 1
            urlName = mylink.get_attribute("text")
            url = mylink.get_attribute("href")
            print("url:", url)
            urlName = sanitize_filename(urlName)
            print("urlName:", urlName)
            subTestName = str(myCount) + "_" + urlName
            #print("subTestName:", subTestName)
            with self.subTest(subTestName, mylink=mylink):
                print("subTestName:", subTestName)

                # changed the following line and included self._testMethodName to fix padma problem
                screenShotName = self.SCREENSHOT_PATH + self._testMethodName + subTestName.rstrip() + '.png'
                self.chromedriver.get_screenshot_as_file(screenShotName.strip())
            '''
    def test_HomePage_Calender_TC(self):
        self.chromedriver.get(self.ISAPAURL)
        print("self.MEED:", self.MEEDURL)
        homeMenu = self.chromedriver.find_element(By.ID, "comp-kdmwbi60itemsContainer").click()
        time.sleep(3)
        hyperLinkList = self.chromedriver.find_elements(By.XPATH, "//a[@href]")
        for mylink in hyperLinkList:
            myHrefvalue = mylink.get_attribute("href");
            print("clicking on hyperlink", mylink.text, myHrefvalue)
            if ("calendar" in myHrefvalue):
                # mylink.click()
                self.chromedriver.execute_script("arguments[0].click();", mylink)
                time.sleep(13)
                print("completed clicking on it")
                break


    def tearDown(self):
        screenShotName = self.SCREENSHOT_PATH + self._testMethodName + '.png'
        # print(screenShotName + ",Name:" + self._testMethodName)
        self.chromedriver.get_screenshot_as_file(screenShotName)
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        print("inside tearDownClass()-")
        #self.chromedriver.close()
        #self.chromedriver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)




