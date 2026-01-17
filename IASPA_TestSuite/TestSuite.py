import os
import time
import unittest
from datetime import datetime
from HTMLTestReports.HTML_TestRunner import HTMLTestRunner
from IASPA.PADMAcademaics_TC import AcdemicPageTest
from IASPA.LoginPage_Submenu_TC import LoginPageSubmenuTest
from IASPA.Login_SM_MyAccount_TC import LoginSMPageAccountTest
from IASPA.Login_SM_MyWallet_TC import LoginPageWalletTest
from IASPA.Login_SM_Myaddress_TC import LoginSMMyaddressTest
from IASPA.Login_SM_Mymembership_TC import LoginSMMembershipTest
from IASPA.Logout_TC import IASPAlogoutPageTest
from IASPA.More_TC import MorePageTest
from IASPA.DPAcademaics_TC import AcdemicPageTest1
from IASPA.Signup_TC import SignupPageTest
from Utilis.CommonDriver import CommonDriver
from Utilis.CommonUtilis import CommonUtils
from IASPA.HomePage_TC import IASPAHomePageTest
from IASPA.About_TC import IASPAAboutPageTest
from IASPA.Culture_TC import IASPACulturePageTest
from IASPA.Sports_TC import IASPASportsPageTest
from IASPA.LoginPage_TC import IASPAloginPageTest1
from IASPA.Login_SM_Profile_TC import LoginProfileTest
from IASPA.Login_SM_Mymembership_TC import LoginSMMembershipTest
from IASPA.Login_SM_MyWallet_TC import LoginPageWalletTest
#from IASPA.IASPA_Sri_TC import IASPAAllPageTest
from IASPA.IASPA_Padma_TC import IASPAAllPageTest

#from HTMLTestReports.HTMLTestRunner import HTMLTestRunner


dir = os.getcwd()
print("CurrentDirectory:" + dir)
CommonUtils.removeFiles("../Reports/", ".html")
CommonUtils.removeFiles("../Reports/images", ".png")
CommonUtils.removeFiles(".",  ".zip")

listOfBrowser = ["EDGE"]
#listOfBrowser = ["FIREFOX", "CHROME", "EDGE"]

for browser in listOfBrowser:
    CommonDriver.browserName = browser
    IASPA_Homepage_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPAHomePageTest)
    #IASPA_Academaic_TCl=unittest.TestLoader().loadTestsFromTestCase(AcdemicPageTest1)
    #IASPA_PAcademaic_TCL = unittest.TestLoader().loadTestsFromTestCase(AcdemicPageTest)
    IASPA_AboutTest_TCL =unittest.TestLoader().loadTestsFromTestCase(IASPAAboutPageTest)
    IASPA_CultureTest_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPACulturePageTest)
    IASPA_SportsTest_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPASportsPageTest)
    IASPA_LoginTest_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPAloginPageTest1)
    IASPA_LogoutTest_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPAlogoutPageTest)
    IASPA_LoginSMAccountTest_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginSMPageAccountTest)
    IASPA_LoginSMMSTest_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginSMMembershipTest)
    IASPA_LoginSMMWTest_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPAloginPageTest1)
    IASPA_LoginSMWTTest_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginPageWalletTest)
    IASPA_LoginSMTest_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginPageSubmenuTest)
    IASPA_MorePage_TCL = unittest.TestLoader().loadTestsFromTestCase(MorePageTest)
    IASPA_SignUp_TCL = unittest.TestLoader().loadTestsFromTestCase(SignupPageTest)
    IASPA_LoginSMProfile_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginProfileTest)
    IASPA_LoginSMMyAddress_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginSMMyaddressTest)
    IASPA_DPAcademaics_TCL = unittest.TestLoader().loadTestsFromTestCase(AcdemicPageTest)
    IASPA_LoginSMMembership_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginSMMembershipTest)
    IASPA_LoginSMWallet_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginPageWalletTest)
    IASPA_Loginpage_Submenu_TCL = unittest.TestLoader().loadTestsFromTestCase(LoginPageSubmenuTest)
    #IASPA_padma_TCL = unittest.TestLoader().loadTestsFromTestCase(IASPAAllPageTest)


    sanityTestSuite = unittest.TestSuite([IASPA_Homepage_TCL,IASPA_AboutTest_TCL,IASPA_CultureTest_TCL,
                                          IASPA_SportsTest_TCL, IASPA_MorePage_TCL,IASPA_LoginTest_TCL,IASPA_LoginSMProfile_TCL,
                                          IASPA_LoginSMAccountTest_TCL,IASPA_LoginSMMSTest_TCL,IASPA_LoginSMMWTest_TCL,IASPA_LoginSMMembership_TCL,
                                          IASPA_LoginSMWallet_TCL,
                                          IASPA_LoginSMTest_TCL,IASPA_LoginSMMyAddress_TCL,IASPA_LogoutTest_TCL])

    singleTestSuite = unittest.TestSuite([IASPA_LoginSMAccountTest_TCL])
    print("CommonDriver().browserName :", CommonDriver.browserName)
    today = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
    print("The Report Date:", today)

    # open the report file
    outfile = open(dir + "\\..\\Reports\\IASPA_SanityTestSuit_Report__" + browser + "_" + today + ".html", "w")

    runner = HTMLTestRunner(stream=outfile, title='IASPA_SanityTestSuit_Report_', description='Acceptance Tests')


    # run the suite
    runner.run(sanityTestSuite)
    #runner.run(singleTestSuite)
    outfile.close()
    time.sleep(5)
'''
ZipFile().createZipFile()
print("Zip file is created")
time.sleep(60)
yahooObj = UMICSendEmail()
yahooObj.test_sendYahooMail()
# End of the zip file creation and send mail
'''
