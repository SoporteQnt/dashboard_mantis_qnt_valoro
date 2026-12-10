import core.config as cf
import services.explorer.explorer as explr

import datetime
import json
import os
import pandas as pd


class Reader:

    def __init__(self):
        self.path_to_read = cf.GLOBAL_DATA
        self.explr_cli = explr.Explorer()

        pass

    def read_data_json(self, filter_id = None):
        dfs  = []
        i    = 1

        if filter_id is not None and isinstance(filter_id, str):
            filter_id = filter_id.strip()
        else:
            filter_id = ''

        try:
            while True:

                raw_file = cf.FILE_DATA_RAW.format(i = i, f = filter_id)
                path_input = os.path.join(self.path_to_read, raw_file )
                print(path_input)

                with open(path_input, mode="r", encoding="utf-8") as file:
                    readed_data = json.load(file)

                df = pd.json_normalize(readed_data["issues"], sep="_")
                print(df.columns)

                if not cf.TRIGGER_TEST:
                    self.explr_cli.move_files(raw_file, cf.GLOBAL_DATA_BACKUP, self.path_to_read)
                

                if len(df) > 0 and len(df) == cf.API_MAX_CALL:
                    dfs.append(df)
                    i += 1
                elif len(df) < cf.API_MAX_CALL:
                    dfs.append(df)
                    break
                else:
                    break

        except Exception as e:
            print(e)

        df = pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame() 
        path_output = os.path.join(cf.GLOBAL_DATA_PROCESING, cf.FILE_DATA_PROCESING.format(d=datetime.datetime.now().strftime("%Y%m%d_%H%M%S")))
        print(path_output)

        # backup
        df.to_csv(path_output)
        return df