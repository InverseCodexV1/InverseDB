from datetime import datetime, timezone
import json


def create_database(storage_name):
    try: 
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        data = {"TIMESTAMP":f"{time_now}",
                "OPERATION":"CREATE_DB",
                }
        
        with open(f"{storage_name}.json","x") as file:
            json.dump(data, file, indent=4)
            
    except OSError as error:
        print("Couldn't create your database, check whether the name follows the format or if you have permissions")

    else:
        print(f"Successfully created your database {storage_name}")

def append(operation, key, value=None, database=None):
    try:
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if database != None:
            if operation == "SET":
                data = {"TIMESTAMP":f"{time_now}",
                        "OPERATION":f"{operation}",
                        "KEY":f"{key}",
                        "VALUE": f"{value}"
                        }

            elif operation == "REMOVE":
                data = {"TIMESTAMP":f"{time_now}",
                        "OPERATION":f"{operation}",
                        "KEY":f"{key}",
                        }
        
            with open(f"{database}.json","a") as file:
                json.dump(data, file, indent=4)
        
        else:
            print("Error! You forgot to point to a database to modify.")
            
                       
    except OSError as error:
        print("Couldn't create your entry, please try again!")
    
    else:
        print("Successfully appended to the database")
