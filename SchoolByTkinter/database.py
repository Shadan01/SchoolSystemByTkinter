import pyodbc

def get_connection():
    connection = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-6MQ3UQR;"
        "DATABASE=School;"
        "Trusted_Connection=yes;"
    )
    return connection