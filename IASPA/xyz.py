time.sleep(10)
acadamics_Locator = WebDriverWait(self.chromedriver, 10). \
    until(lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

# print('acadamics.innerHTML:', acadamics_Locator.get_attribute("href"))
actions = ActionChains(self.chromedriver)
actions.move_to_element(acadamics_Locator)
actions.perform()

acadamic_ypl = WebDriverWait(self.chromedriver, 10). \
    until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='YPL']"))
acadamic_ypl.click()
print('***********************YPL click is complete **************')
time.sleep(7)
acadamics_Locator = WebDriverWait(self.chromedriver, 10). \
    until(lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

acadamic_ypl = WebDriverWait(self.chromedriver, 10). \
    until(lambda driver: self.chromedriver.find_element(By.XPATH, "//p[text()='YPL']"))
acadamic_ypl.click()
print('***********************YPL click is complete **************')
time.sleep(7)
acadamic_ExtraActivities = WebDriverWait(self.chromedriver, 10). \
    until(lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))

acadamic_ExtraActivities.click()
print('***********************ExtraActivities click is complete **************')
time.sleep(6)
# acadamics_Locator=WebDriverWait(self.chromedriver,10).\
# until(lambda driver :self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a']"))
acadamic_OtherResources = WebDriverWait(self.chromedriver, 10). \
    until(lambda driver: self.chromedriver.find_element(By.XPATH, "//ul[@id='comp-kdmwbi60itemsContainer']/li[3]/a"))
acadamic_OtherResources.click()
print('***********************OtherResources click is complete **************')


