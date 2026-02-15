# import os
# from dotenv import load_dotenv

# load_dotenv()

# class Config:
#     SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret")

#     SQLALCHEMY_DATABASE_URI = (
#         "mssql+pyodbc:///?odbc_connect="
#         + os.getenv("SQLSERVER_CONNECTION_STRING")
#     )

#     SQLALCHEMY_TRACK_MODIFICATIONS = False

import os
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret")

    raw_conn_str = os.getenv("SQLSERVER_CONNECTION_STRING")
    params = urllib.parse.quote_plus(raw_conn_str)

    SQLALCHEMY_DATABASE_URI = "mssql+pyodbc:///?odbc_connect=%s" % params
    SQLALCHEMY_TRACK_MODIFICATIONS = False

