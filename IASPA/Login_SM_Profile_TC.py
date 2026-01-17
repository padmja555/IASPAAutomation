from selenium.webdriver.common.by import By
import unittest
import time
from Utilis.CommonDriver import CommonDriver

class LoginProfileTest(unittest.TestCase):
    SCREENSHOT_PATH ='../Reports/images/'
    ISAPAURL = "https://iaspahebron.wixsite.com/website"
    linksDict = {
    }
    @classmethod
    def setUpClass(self):
        print("inside setupClass()")
        self.driver = CommonDriver().getDriver()
    def IASPA_Loginpage(self):
        self.driver.get(self.ISAPAURL)
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[@class='YT_9QV']").click()
        time.sleep(5)
        #self.driver.find_element(By.XPATH, "//span[normalize-space()='Sign up with Google']").click()

        self.driver.find_element(By.XPATH, "//button[contains(text(),'Log In')]").click()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//span[normalize-space()='Log in with Email']").click()
        self.driver.find_element(By.XPATH, "//form/div[1]/div[1]/div/div/div/input").send_keys("pamidi2021@yahoo.com")
                                       #"//input[@id='input_input_emailInput_SM_ROOT_COMP654']").send_keys("pamidi2021@yahoo.com")
        self.driver.find_element(By.XPATH, "//form/div[1]/div[2]/div/div/div/input").send_keys("Sambrajyam$123")
                                       #"//input[@id='input_input_passwordInput_SM_ROOT_COMP654']").send_keys("Sambrajyam$123")
        self.driver.find_element(By.XPATH, "//span[@class='M3I7Z2 wixui-button__label'][normalize-space()='Log In']").click()

    def test_IASPA_Login_Profile_TC(self):
        self.driver.get(self.ISAPAURL)
        self.IASPA_Loginpage()
        time.sleep(3)
        self.driver.find_element(By.XPATH, "//div[@class='GVjl6y']//*[name()='svg']").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//span[contains(text(),'Profile')]").click()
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


        #self.assertTrue("Sucessfuly Login into IASPAMy Profile Account page ", True)
    ''''
    def test_IASPA_Login_Profile_Update_TC(self):
        self.driver.get(self.ISAPAURL)
        self.IASPA_Loginpage()
        self.IASPA_Login_Profile_TC()
        time.sleep(4)
        self.driver.find_element(By.XPATH,"/html/body/div[1]/div/div[4]/div/main/div/div/div/div[2]/div/div/div/div/div/div[2]/form/div[1]/div[2]/div/div/button[2]/span/div").click()
        time.sleep(2)
        self.driver.find_element(By.XPATH, "//input[@id='4aac7575-5e62-4a90-a623-91a23a695c98']").send_keys("padma")
        self.driver.find_element(By.XPATH, "//input[@id='39052d47-1313-457b-9993-4e2df3169149']").send_keys("vathi")
        self.driver.find_element(By.XPATH, "//input[@id='8168c20a-bd74-4071-bf6e-b81b61f0dd5f']").send_keys(7893460423)
        self.driver.find_element(By.XPATH, "//div[@class='s_LYEbX']//div[@class='su0EKf8']").click()



        time.sleep(3)
        profileObj = self.driver.find_element(By.XPATH,"//span[contains(text(),'IASPA')]']")
                                                #"//main/header/h1")
        print("Result value:" + profileObj.text)
        if (profileObj.text == "IASPA"):
            print("\n Inside if:" + profileObj.text)
            self.assertTrue("Sucessfuly Login into IASPAMy Profile Account page ", True)
        else:
            self.assertFalse("Login into IASPA Profile link is not working. Please create defect in JIRA.", False)


        '''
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