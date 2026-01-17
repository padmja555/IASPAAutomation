from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.edge.service import Service as EdgeService
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from selenium.webdriver.chrome.service import Service as ChromeService

class CommonDriver():
    SCREENSHOT_PATH = 'Reports/images/'
    browserName ="EDGE"
    def getDriver(self):
        print("CommonDriver.browserName:", self.browserName)
        if(self.browserName=="CHROME"):
            print("I am in the chrome browser")
            self.driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager(path='../Drivers/').install()))
            self.driver.implicitly_wait(5)
            #options = selenium.webdriver.ChromeOptions()
        elif(self.browserName=="EDGE"):
              print("I am in Edage block")
              #self.driver = webdriver.Edge(self.EDGE)
              self.driver = webdriver.Edge(
                  service=EdgeService(EdgeChromiumDriverManager(path="./../Drivers").install()))
        elif(self.browserName =="FIREFOX"):
            firefox_options = Options()
            firefox_options.binary_location = r'C:\Users\padma.DESKTOP-ODC64OD\AppData\Local\Mozilla Firefox\firefox.exe'

            self.driver = webdriver.Firefox(service=FirefoxService(GeckoDriverManager(path="./../Drivers").install()),
                                            options=firefox_options)
            #time.sleep(5)
            self.driver.set_page_load_timeout(30)
        self.driver.implicitly_wait(5)
        self.driver.maximize_window()
        return self.driver