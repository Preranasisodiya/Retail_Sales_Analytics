
import configparser
config = configparser.ConfigParser()
config.read("config/db_config.ini")

"""
host = config["database"]["host"]
user = config["database"]["user"]
database = config["database"]["database"]

print("Host:", host)
print("User:", user)
print("Database:", database)
"""

DB_NAME = config["database"]["database"]  # Global variable

def show_db():
    user = config["database"]["user"]     # Local variable
    print(DB_NAME)
    print(user)

show_db()
