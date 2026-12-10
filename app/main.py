from core import config as cf
from services.workers.builder_data import BuilderData

import datetime

class main():

    def __init__(self):

        self.builder_data = BuilderData()
        pass

    def main(self):
        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("Starting process to build data from mantis")
        self.builder_data.build_issues_filtered("803")
        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print("Process finished successfully")


# main().run_issues_filtered("803")
main().main()