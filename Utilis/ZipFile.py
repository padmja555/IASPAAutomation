import datetime
import shutil


class ZipFile():
    SOURCEFOLDER = "C:/Srasys-2023/MeReg/Reports"
    TARGETFOLDER = "C:/Srasys-2023/MeReg/Archives/Mereg_Test_Reports_"

    def createZipFile(self):
        myDay = datetime.datetime.now().strftime('%m%d%Y')
        print("zip is started")
        shutil.make_archive(self.TARGETFOLDER + myDay, "zip", self.SOURCEFOLDER)
