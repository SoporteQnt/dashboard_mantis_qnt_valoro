###        ...     ..      ..                                    s       .   
###      x*8888x.:*8888: -"888:                                 :8      @88>    .x+=:.  
###     X   48888X `8888H  8888                  u.    u.      .88      %8P    z`    ^% 
###    X8x.  8888X  8888X  !888>        u      x@88k u@88c.   :888ooo    .        .   <k
###    X8888 X8888  88888   "*8%-    us888u.  ^"8888""8888" -*8888888  .@88u    .@8Ned8"
###    '*888!X8888> X8888  xH8>   .@88 "8888"   8888  888R    8888    ''888E` .@^%8888" 
###      `?8 `8888  X888X X888>   9888  9888    8888  888R    8888      888E x88:  `)8b.
###      -^  '888"  X888  8888>   9888  9888    8888  888R    8888      888E 8888N=*8888
###       dx '88~x. !88~  8888>   9888  9888    8888  888R   .8888Lu=   888E  %8"    R88
###     .8888Xf.888x:!    X888X.: 9888  9888   "*88*" 8888"  ^%888*     888&   @8Wou 9% 
###    :""888":~"888"     `888*"  "888*""888"    ""   'Y"      'Y"      R888".888888P`  
###        "~'    "~        ""     ^Y"   ^Y'                             ""  `   ^"F    
###                                                                          

from dotenv import load_dotenv
from pathlib import Path
import os

global_base_dir = Path(__file__).resolve().parent
load_dotenv( dotenv_path = os.path.join(global_base_dir, 'config.env'))


## environment variables
ENV_API_KEY = os.environ.get("API_KEY")
ENV_API_URL = os.environ.get("API_URL")


## Global variables
GLOBAL_LOGGER_LEVEL = os.environ.get("G_LOGS_LEVEL", "1")


## Global paths
GLOBAL_DATA           = './data/'
GLOBAL_DATA_PROCESSED = './data/processed/'
GLOBAL_DATA_PROCESING = './data/procesing/'
GLOBAL_DATA_BACKUP    = './data/backup/'
GLOBAL_LOGS           = './logs/'


## Triggers
"""
This trigger allow the movement of the files from the raw data folder to the backup folder, 
this is useful to avoid reprocessing the same files again. if the process is running for production, 
this trigger should be set to False, if the process is running for testing, this trigger should be set to True.
"""
TRIGGER_TEST = True
TRIGGER_GLOBAL_READ_CSV = False
TRIGGER_GLOBAL_READ_CSV_FILE = ''


## Files generated 
FILE_DATA_RAW = "issues_filtered_{i}_{f}.json"
FILE_DATA_PROCESING = "issues_filtered_concat_{d}.csv"
FILE_DATA_PROCESSED = "issues_to_load_{d}.csv"


## BQ 
BQ_PROJECT = 'capable-arbor-209819'
BQ_DATASET = 'mantis_reporte'

BQ_TABLE_GENERAL = 'mantis_reporte_general'
BQ_TABLE_GENERAL_IFEXST = 'replace'

## API CALLS
API_KEY = ENV_API_KEY
API_URL = ENV_API_URL
API_MAX_CALL =  500

API_ISSUES_CALLER = 'issues?page={i}'
API_ISSUES_PATH_FILE = './data/issues_{i}.json'

API_ISSUES_FILTER_CALLER = 'issues?filter_id={y}&page_size={x}&page={i}'
API_ISSUES_FILTER_PATH_FILE = './data/issues_filtered_{i}_{f}.json'

API_USERS_ME_CALLER = 'users/me'
API_USERS_ME_PATH_FILE = './data/users_{i}.json'

API_USERS_ME_TOKEN_CALLER = 'users/me/token'
API_USERS_ME_TOKEN_PATH_FILE = './data/users_token_{i}.json'

## COLUMNS
ETL_COLUMNS_REQUIRED = {
    'id'                    :  ['id'                    , 'int64'      , 'required'],
    'summary'               :  ['summary'               , 'str'        , 'required'],
    'description'           :  ['description'           , 'str'        , 'required'], 
    'created_at'            :  ['created_at'            , 'datetime64' , 'required'],
    'updated_at'            :  ['updated_at'            , 'datetime64' , 'required'],
    'attachments'           :  ['attachments'           , 'str'        , 'required'],
    'notes'                 :  ['notes'                 , 'str'        , 'required'],
    'history'               :  ['history'               , 'str'        , 'required'],
    'project_id'            :  ['project_id'            , 'int64'      , 'required'],
    'project_name'          :  ['project_name'          , 'str'        , 'required'],
    'category_id'           :  ['category_id'           , 'int64'      , 'required'],
    'category_name'         :  ['category_name'         , 'str'        , 'required'],
    'version_id'            :  ['version_id'            , 'float64'    , 'required'],
    'version_name'          :  ['version_name'          , 'str'        , 'required'],
    'reporter_id'           :  ['reporter_id'           , 'int64'      , 'required'],
    'reporter_name'         :  ['reporter_name'         , 'str'        , 'required'],
    'reporter_real_name'    :  ['reporter_real_name'    , 'str'        , 'required'],
    'reporter_email'        :  ['reporter_email'        , 'str'        , 'required'],
    'handler_id'            :  ['handler_id'            , 'int64'      , 'required'],
    'handler_name'          :  ['handler_name'          , 'str'        , 'required'],
    'handler_real_name'     :  ['handler_real_name'     , 'str'        , 'required'],
    'handler_email'         :  ['handler_email'         , 'str'        , 'required'],
    'status_id'             :  ['status_id'             , 'int64'      , 'required'],
    'status_name'           :  ['status_name'           , 'str'        , 'required'],
    'status_label'          :  ['status_label'          , 'str'        , 'required'],
    'status_color'          :  ['status_color'          , 'str'        , 'required'],
    'resolution_id'         :  ['resolution_id'         , 'int64'      , 'required'],
    'resolution_name'       :  ['resolution_name'       , 'str'        , 'required'],
    'resolution_label'      :  ['resolution_label'      , 'str'        , 'required'],
    'view_state_id'         :  ['view_state_id'         , 'int64'      , 'required'],
    'view_state_name'       :  ['view_state_name'       , 'str'        , 'required'],
    'view_state_label'      :  ['view_state_label'      , 'str'        , 'required'],
    'priority_id'           :  ['priority_id'           , 'int64'      , 'required'],
    'priority_name'         :  ['priority_name'         , 'str'        , 'required'],
    'priority_label'        :  ['priority_label'        , 'str'        , 'required'],
    'severity_id'           :  ['severity_id'           , 'int64'      , 'required'],
    'severity_name'         :  ['severity_name'         , 'str'        , 'required'],
    'severity_label'        :  ['severity_label'        , 'str'        , 'required'],
    'reproducibility_id'    :  ['reproducibility_id'    , 'int64'      , 'required'],
    'reproducibility_name'  :  ['reproducibility_name'  , 'str'        , 'required'],
    'reproducibility_label' :  ['reproducibility_label' , 'str'        , 'required'],
    'relationships'         :  ['relationships'         , 'str'        , 'required'],
    'due_date'              :  ['due_date'              , 'datetime64' , 'required'],
    'monitors'              :  ['monitors'              , 'str'        , 'required'],
    'tags'                  :  ['tags'                  , 'str'        , 'required']
}