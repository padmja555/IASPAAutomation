import datetime
from selenium.webdriver.common.by import By
import time
import unittest
from  Utilis.CommonDriver import CommonDriver
class MeRegSendEmail(unittest.TestCase):

    URL= "https://login.yahoo.com/?display=login&.intl=ie&done=https%3A%2F%2Fwww.yahoo.com%2F&prefill=0&prompt=login&chllngnm=fail"

    UID = "pamidi2021@yahoo.com"
    PWD = "Sambrajyam$123"
    UPLOADPATH ="C:/Srasys-2023/MeReg/Archives/"
    UPLOADFILENAME = "Mereg_Test_Reports_"
    EMAIL_TO ="padmavathi4a0@gmail.com;himanshugodara23@gmail.com;" \
              "anuradha@srasysinc.com;srini@srasysinc.com;" \
              "padmavathi555divyakolu@gmail.com"
    EMAIL_SUBJECT = "MEREG Automated python testing HTML report - "
    EMAIL_BODY = " Hello Team, \n\n " \
                 "Please find attached is the auto-generated test report generated for MEREG application using selenium python scripts." \
                 " Please take a look at it and fix the scenario which are in failed status." \
                 "\n\n" \
                 "\n\n"\
                 "Thanks, \n" \
                 "Padma P, \n" \
                 "Test engineer,\n"\
                 "Srasys Inc\n"\
                 "Note : This is Auto generated email." \
                 " Please send an email to unsubscribe padmavathi555divyakolu@gmail.com"

    @classmethod
    def setUpClass(self):
        self.mydriver = CommonDriver().getDriver()

    def setUp(self):
        print("I an set up method")

    def test_sendYahooMail(self):
        self.mydriver = CommonDriver().getDriver()
        #self.EMAIL_TO = "padmavathi555divyakolu@gmail.com"

        toDay = datetime.datetime.now().strftime('%m%d%Y')
        print("I am testing")
        self.mydriver.get(self.URL)
        self.mydriver.find_element(By.XPATH, "//input[@id='login-username']").send_keys(self.UID)
        time.sleep(2)
        self.mydriver.find_element(By.XPATH, '//input[@id=\'login-signin\']').click()
        # self.mydriver.find_element((By.XPATH, "//button[@id='login-signin']")).click()
        self.mydriver.find_element(By.XPATH, '//input[@id=\'login-passwd\']').send_keys(self.PWD)

        self.mydriver.find_element(By.XPATH, "//*[@id='login-signin']").click()
        time.sleep(2)
        self.mydriver.find_element(By.XPATH, "//a[@id='ybarMailLink']").click()
        # Clik on the compose the link
        self.mydriver.find_element(By.XPATH, "//a[@data-test-id='compose-button']").click()
        #self.mydriver.find_element(By.LINK_TEXT, "Compose").click()
        # time.sleep(3)

        # send the  meassage
        self.mydriver.find_element(By.XPATH, "//*[@id='message-to-field']").send_keys(self.EMAIL_TO )
        # send the subject message
        self.mydriver.find_element(By.XPATH,
                                 "//*[@id='mail-app-component']/div/div/div/div[1]/div[3]/div/div/input").\
            send_keys(self.EMAIL_SUBJECT + toDay)

        time.sleep(2)
        # body message
        self.mydriver.find_element(By.XPATH, "//*[@id='editor-container']/div[1]").\
            send_keys(self.EMAIL_BODY)
        print("completed")
        # Upload the file
        self.mydriver.find_element(By.XPATH,
                                 "//button[@data-test-id='icon-btn-attach']").click()
        #self.mydriver.find_element(By.XPATH, "//ul[@data-test-id='attach-files-menu']//li[@name='attach-from-computer']//button").click()

        # uploadfile attachment -- option 2
        time.sleep(5)
        fullPath = self.UPLOADPATH + self.UPLOADFILENAME + toDay + ".zip"
        #fileInputElement = self.mydriver.find_element(By.XPATH,"//button[@data-test-id='icon-btn-attach']")
        fileInputElement = self.mydriver.find_element(By.XPATH,"//input[@type='file']")
        fileInputElement.send_keys(fullPath)

        time.sleep(18)

        # Click send button
        self.mydriver.find_element(By.XPATH,
                                 "//button[@data-test-id='compose-send-button']").click()

    def tearDown(self):
        # print("Test is completed")
        # self.mydriver.close()
        # self.mydriver.quit()
        print("Test Completed")

    @classmethod
    def tearDownClass(self):
        #self.mydriver.close()
        #self.mydriver.quit()
        print("Test Completed")



if __name__ == "__main__":
    unittest.main()

