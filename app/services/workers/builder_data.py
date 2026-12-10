from core import config as cf
from repositories.api import api
from repositories.etl import etl
from services.reader import reader

import datetime
import os

class BuilderData:
    def __init__(self):
        self.api_cli = api.Api
        self.reader_cli = reader.Reader
        self.etl_cli = etl.etl
        pass

    def build_issues_filtered(self, filter_id):

        step = 1

        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | getting data from mantis")
        try:
            self.api_cli().consume_issues(filter_id)
            
            step += 1
        except Exception as e:
            print(f"Step {step} | getting data from mantis failed: {e}")



        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | reading data from mantis")
        try:
            print("Reading json data to build database...")
            df_to_load = self.reader_cli().read_data_json(filter_id)
            print("json data is readed completly, process was finished sucesfully")
            
            step += 1
        except Exception as e:
            print(f"Step {step} | reading data from mantis failed: {e}")


        
        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | Trigger reader csv")
        try:
            if cf.TRIGGER_GLOBAL_READ_CSV:
                print(cf.GLOBAL_DATA_PROCESING)
                print(cf.TRIGGER_GLOBAL_READ_CSV_FILE)

                result = self.etl_cli().ETL_get_data(
                    cf.GLOBAL_DATA_PROCESING, 
                    cf.TRIGGER_GLOBAL_READ_CSV_FILE, 
                    sheet_name = cf.TRIGGER_GLOBAL_READ_CSV_FILE
                )
                print(result)
            else:
                print(f"Step {step} | Trigger reader csv skiped")
            
            step += 1        
        except Exception as e:
            print(f"Step {step} | Trigger reader csv failed: {e}")



        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | Dropping columns not necessaries")
        try:
            print("dropping columns not necessaries to load")
            df_to_load = df_to_load.drop(
                columns={
                    'additional_information', 'steps_to_reproduce', 'target_version_id',
                    'attachments','history','status_label','status_color','sticky',
                    'resolution_label','view_state_label','priority_label','tags',
                    'severity_label','reproducibility_id','reproducibility_name',
                    'reproducibility_label','notes','version_id','version_name',
                    'os_build', 'target_version_name', 'steps_to_reproduce',
                    'fixed_in_version_id', 'fixed_in_version_name', 
                }
            )
            print("dropped columns not necessaries to load sucesfully")
            
            step += 1
        except Exception as e:
            print(f"Step {step} | Dropping columns not necessaries failed: {e}")



        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | Cleaning data to process and load")
        try:
            print("cleaning data and setting data types")
            columns_to_load = {
                col: [col, str(dtype)] 
                for col, dtype in zip(df_to_load.columns, df_to_load.dtypes)
            }

            status, df_clean = self.etl_cli().ETL_generic_cleanner(
                df_etl  = df_to_load,
                fetched_columns = columns_to_load,
                columns = cf.ETL_COLUMNS_REQUIRED,
            )

            if status == 1:
                print("cleaning data and setting data types sucessfully")
            else:
                print("cleaning data and setting data types failed")
            
            step += 1
        except Exception as e:
            print(f"Step {step} | Cleaning data to process and load failed: {e}")



        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | saving backup pre-processing and pre-load")
        try:
            print("saving copy about data to load")
            path_output = os.path.join(cf.GLOBAL_DATA_PROCESSED, cf.FILE_DATA_PROCESSED.format(d=datetime.datetime.now().strftime("%Y%m%d_%H%M%S")))
            df_clean.to_csv(path_output)
            print("saved copy about data to load sucessfully")
            
            step += 1
        except Exception as e:
            print(f"Step {step} | saving backup pre-processing and pre-load failed: {e}")



        print(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        print(f"Step {step} | loading data in Bigquery")
        try:
            print("Loading...")
            status, message = self.etl_cli().ETL_load_bq(df_clean, f"{cf.BQ_DATASET}.{cf.BQ_TABLE_GENERAL}" , cf.BQ_PROJECT, cf.BQ_TABLE_GENERAL_IFEXST)

            print(cf.BQ_TABLE_GENERAL , cf.BQ_PROJECT, cf.BQ_TABLE_GENERAL_IFEXST)

            if status:
                print(f"loaded sucessfully: {message}")
            else:
                print(f"failed to load: {message}")
            
            step += 1
        except Exception as e:
            print(f"Step {step} | loading data in Bigquery failed: {e}")