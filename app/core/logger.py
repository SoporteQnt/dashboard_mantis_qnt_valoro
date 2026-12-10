from datetime import datetime
from core import config as cf

import logging as logs
import os 

class GlobalLogger:

    # classlog == __class__.__name__ of the module that is calling this logger
    def __init__(self, classlog : str):
        
        self.classlog = classlog                    
        self.logs_path = ''

        date = datetime.now().strftime("%Y-%m-%d")  # Get current date and time for log file naming

        try:
            self.logs_path = os.path.join(cf.GLOBAL_LOGS,self.classlog)
            os.makedirs(self.logs_path, exist_ok=True)  
            print(self.logs_path)
        except:
            self.logs_path = os.path.join(cf.GLOBAL_LOGS,self.classlog)

        self.classlog = classlog
        self.file_log = f'{self.logs_path}/{self.classlog}_{date}.log'
        print(self.file_log)

        ## define name logger with the __name__ of the module
        self.logger = logs.getLogger(self.classlog) 
        
        ## define logger level based on environment variable
        try:
            levels = {
                1: logs.DEBUG,
                2: logs.INFO,
                3: logs.WARNING,
                4: logs.ERROR,
                5: logs.CRITICAL
            }

            level = int(cf.GLOBAL_LOGGER_LEVEL, "1")

            self.logger.setLevel(levels.get(level, logs.DEBUG))
        except :
            # Default to DEBUG if no valid level is set
            print("Invalid log level specified in environment variable. Defaulting to DEBUG.")
            self.logger.setLevel(logs.DEBUG)
        
        # formatter to define the log message format
        # example: 2023-10-05 12:34:56,789 | NAME | LEVEL | This is a log message
        formatter = logs.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
        
        console_handler = logs.StreamHandler()      
        console_handler.setFormatter(formatter)

        file_handler = logs.FileHandler(self.file_log)
        file_handler.setFormatter(formatter)

        if not self.logger.handlers:
            self.logger.addHandler(console_handler)
            self.logger.addHandler(file_handler)

    def get_logger(self):
        return self.logger