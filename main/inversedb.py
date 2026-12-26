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
                    choices=['CREATE_DB', 'SET', 'REMOVE', 'VALUE' ] 
                    ,help="What operation to do: CREATE_DB, APPEND, SET, REMOVE, VALUE")

parser.add_argument("--database",
                    help="Points to the database file you are trying to modify.")

parser.add_argument("key", 
                    help="Which key to do the operation on")

parser.add_argument("--value",
                    help="(Optional) Value to add to the key.")


args = parser.parse_args()  

# Main Programs

if args.operation == "CREATE_DB":
    print("Creating database...")
    storage.create_database(args.key)



if args.operation == "SET":
    print("Appending to database...")
    storage.set(args.operation, args.key, args.value, args.database)
    