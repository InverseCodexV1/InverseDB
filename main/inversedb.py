import json
import os
import argparse
from datetime import datetime, timezone

import storage 


# Create the reader
parser = argparse.ArgumentParser(
    description="Manage your CLI based Append-Only InverseDB",
    epilog="Example: inversedb.py CREATE Storage"
)


# Add Arguments
parser.add_argument("operation",
                    choices=['CREATE_DB', 'APPEND', 'SET', 'REMOVE', 'VALUE' ] 
                    ,help="What operation to do: CREATE_DB, APPEND, SET, REMOVE, VALUE")

parser.add_argument("key", 
                    help="Which key to do the operation on")

parser.add_argument("--value",
                    help="(Optional) Value to add to the key.")


args = parser.parse_args()  

# Main Programs

if args.operation == "CREATE_DB":
    try:
        time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        storage_name = args.key
        data = {"TIMESTAMP":f"{time_now}",
                "OPERATION":f"{args.operation}",
                }
        
        with open(f"{args.key}.json", "w") as file:
            json.dump(data, file, indent=4)
        
    except OSError as error:
        print("Couldn't create your database, check whether the name follows the format or if you have permissions")

    else:
        print(f"Successfully created your database {args.key}")
