from pathlib import Path
import pandas as pd
import urllib
import os
from sqlachemy import create_engine
from dotenv import load_dotenv

# __file__ is 'experiment/phase-0/ingest_legacy_data.py'
script_dir = Path(__file__).resolve().parent
project_root = script_dir.parents[0] 

load_dotenv(project_root / ".env")

data_path = os.getenv("SQL_SERVER_HOST", "localhost")
data_path = os.getenv("SQL_SERVER_PORT", "1433")