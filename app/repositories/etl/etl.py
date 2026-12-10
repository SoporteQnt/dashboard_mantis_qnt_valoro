import os
import numpy as np
import pandas_gbq
import pandas as pd
import re
import unicodedata

class etl:

    def __init__(self):
        pass

    def _str_remove_acents(self, text):
        if isinstance(text, str):
            text = text.translate(str.maketrans({
                'ç': 'c', 'Ç': 'C',
                'ø': 'o', 'Ø': 'O',
                'ł': 'l', 'Ł': 'L',
                'đ': 'd', 'Đ': 'D',
                'ð': 'd', 'Ð': 'D',
                'þ': 'th', 'Þ': 'Th',
                'æ': 'ae', 'Æ': 'AE',
                'œ': 'oe', 'Œ': 'OE',
            }))
            return''.join(c for c in unicodedata.normalize('NFD', text) if unicodedata.category(c) != 'Mn')
        return text

    def ETL_get_data(self, rute, file, sheet_name: str | None = None):
        
        if file.lower().endswith('.csv'):
            try:
                # sep=None con engine='python' detecta automáticamente si viene con , ; | o \t
                df_etl = pd.read_csv(rute, sep=None, engine='python', )
                df_etl.columns = df_etl.columns.astype(str).str.strip()
                return df_etl
            except Exception as e:
                print(f"FLG ETL | Error intentando abrir .csv ({file}): {e}")
                return False  

        elif file.lower().endswith(('.xlsx', '.xls', '.xlsm')):
            try:
                decrypted_workbook = os.path.join(rute, file)
                if decrypted_workbook is False:
                    return False

                if isinstance(sheet_name, str):
                    df_etl = pd.read_excel(decrypted_workbook, sheet_name=sheet_name)
                else:
                    df_etl = pd.read_excel(decrypted_workbook)
                
                df_etl.columns = df_etl.columns.astype(str).str.strip()
                return df_etl

            except Exception as e:
                print(f"FLG ETL | Ha fallado la apertura del Archivo Excel ({file}): {e}")
                return False

        else:
            print(f"FLG ETL | Formato no soportado para el archivo: {file}")
            return False

    def ETL_custom_cleanner_to_number(self, series: pd.Series, dtpye: str = 'int') -> pd.Series:

        # 1. Convertir a string y detectar negativos contables entre paréntesis: (1,234.50)
        s = series.astype(str).str.strip()
        is_neg = s.str.startswith('(') & s.str.endswith(')')

        # 2. Limpiar texto y símbolos monetarios, conservando dígitos, comas, puntos y signo menos
        s = s.str.replace(r'[^\d,.-]', '', regex=True)
        
        # 3. Formato latino: si hay un punto antes de una coma (ej. 250.000,00 o 1.234.567,89)
        is_latino = s.str.contains(r'\..*,', regex=True)
        s_latino = s.str.replace('.', '', regex=False).str.replace(',', '.', regex=False)
        s = s.str.replace(',', '', regex=False).mask(is_latino, s_latino)
        
        # 4. Conversión numérica vectorizada
        num = pd.to_numeric(s, errors='coerce').fillna(0)
        num = num.mask(is_neg, -num)
        return num.round().astype('int64') if dtpye == 'int' else num.astype('float64')

    def ETL_custom_cleanner_repL(self , x):
        if pd.isna(x):
            return '0'
        return re.sub(r'[a-zA-ZáéíóúÁÉÍÓÚñÑ ]', '0', str(x))

    def ETL_custom_cleanner_to_string_or_null(self, series: pd.Series) -> pd.Series:
        
        # 1. Asegurar tipo string y remover espacios en los extremos
        s = series.astype("string").str.strip()
        
        # 2. Reemplazar cualquier variante de nulo/vacío por pd.NA
        null_values = ['', 'nan', 'none', 'null', 'n/a']
        return s.mask(s.str.lower().isin(null_values), pd.NA)

    def ETL_custom_cleanner_hard_cast_date(self, series: pd.Series) -> pd.Series:
        # 1. Intentar primero el formato ISO estándar: YYYY-MM-DD
        dt = pd.to_datetime(series, format='%Y-%m-%d', errors='coerce')

        # 2. Para los que fallaron, probar formato latino (%d/%m/%Y) y luego US (%m/%d/%Y)
        for fmt in ('%d/%m/%Y', '%m/%d/%Y'):
            if not dt.isna().any():
                break
            dt = dt.fillna(pd.to_datetime(series, format=fmt, errors='coerce'))
        return dt

    def ETL_generic_cleanner(self, df_etl, fetched_columns , columns):

        ## generic clean data
        #
        #  WARNING: 
        #  if Data need especific clean do it before that step in the execution
        #
        #  this function expected this estructure for columns
        #
        #  {
        #       'Col_name': ['name_col_bd', 'str',          'requiered'],    text
        #       'Col_name': ['name_col_bd', 'int64',        'requiered'],    integer with null values
        #       'Col_name': ['name_col_bd', 'numeric',      'optional'],     float with null values       
        #       'Col_name': ['name_col_bd', 'boolean',      'optional'],     bool with null       
        #       'Col_name': ['name_col_bd', 'datetime64',   'optional'],     datetime precise cast to format YYYYMMDD       
        #       'Col_name': ['name_col_bd', 'timedelta64',  'optional'],     time lapse bethween diferent moments       
        #       'Col_name': ['name_col_bd', 'category',     'optional']      map for values repetitives (set)   
        #  } 

        try: 
            # casting and clean columns with columns recived 
            for col in fetched_columns:

                if columns[col][1] == "str": 
                    df_etl[col] = df_etl[col].astype("object")
                    mask = df_etl[col].notnull()
                    df_etl.loc[mask, col] = (
                        df_etl.loc[mask, col]
                            .astype(str)
                            .apply(self._str_remove_acents)
                            .str.replace(r'[^A-Za-z0-9\s]', '', regex=True)
                            .str.replace(r'\s+', ' ', regex=True)
                            .str.strip()
                    )
                    df_etl[col] = df_etl[col].astype("str")

                elif columns[col][1] == "int64":
                    df_etl[col] = pd.to_numeric(df_etl[col], errors='coerce').round().astype('Int64')

                elif columns[col][1] == "numeric":
                    df_etl[col] = pd.to_numeric(df_etl[col], errors='coerce')

                elif columns[col][1] == "money":
                    df_etl[col] = df_etl[col].astype(str).map(lambda x : x.replace(',','.')).astype(np.float64)

                elif columns[col][1] == "boolean":
                    bool_map = {
                        'TRUE': True,   '1': True,  'SI': True,  True: True,   1: True,   
                        'FALSE': False, '0': False, 'NO': False, False: False, 0: False
                    }
                    df_etl[col] = df_etl[col].astype(str).str.upper().strip().map(bool_map).astype('boolean')

                elif columns[col][1] == "datetime64":
                    # df_etl[col] = self.ETL_custom_cleanner_hard_cast_date(df_etl[col])
                    df_etl[col] = pd.to_datetime(df_etl[col], errors= 'coerce', utc=True)
                    # df_etl[col] = df_etl[col].dt.strftime('%Y-%m-%d')

                elif columns[col][1] == "timedelta64":
                    df_etl[col] = pd.to_timedelta(df_etl[col], errors= 'coerce')

                elif columns[col][1] == "category":
                    df_etl[col] = df_etl[col].astype('category')

                else:
                    print(f"FLG ETL | tipo de dato invalido se casteara a str: {col}")
                    df_etl[col] = df_etl[col].astype('str')                

                ## rename   
                df_etl = df_etl.rename(columns = {col: columns[col][0]})

        except Exception as e :
            print (f"FLG ETL | Error procesando columna '{col}': {e}")
            return False, None

        return True , df_etl

    def ETL_load_bq(self, df_etl, table_destination, project_id, if_exist = None ):

        if if_exist is None and isinstance(table_destination, str) and table_destination.strip():
            if_exist = 'replace'
        elif if_exist not in ['fail', 'replace', 'append']:
            print("argument declared for 'if_exist' is invalid, defaulting to 'replace'")
            if_exist = 'replace'
        elif not isinstance(table_destination, str) or not table_destination.strip():
            print("argument declared for 'table_destination' is invalid, cannot load to BigQuery")
            return False, "Invalid table destination"

        try:
            pandas_gbq.to_gbq(df_etl,table_destination,project_id,if_exists=if_exist)
            return True, 'done'
        except Exception as e:
            return False, e