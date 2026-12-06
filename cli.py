from pymongo import MongoClient
from pprint import pprint
from dotenv import load_dotenv
import psycopg
import os

# MongoDB imports
from mongodb.mg_queries import (
    get_complete_reading as mongo_get_complete_reading,
    get_non_standard_readings as mongo_get_non_standard_readings,
    count_card_occurrences as mongo_count_card_occurrences,
    count_reversed_card_occurrences as mongo_count_reversed_card_occurrences,
    most_frequent_card as mongo_most_frequent_card
)

# PostgreSQL imports
from postgresql.pg_queries import (
    get_complete_reading as pg_get_complete_reading,
    get_non_standard_readings as pg_get_non_standard_readings,
    count_card_occurrences as pg_count_card_occurrences,
    count_reversed_card_occurrences as pg_count_reversed_card_occurrences,
    most_frequent_card as pg_most_frequent_card
)

load_dotenv()

# --------------------------------------------------
# MongoDB Connection
# --------------------------------------------------

mongo_client = MongoClient(os.getenv("MONGODB_URI"))

mongo_db = mongo_client[os.getenv("DATABASE_NAME")]

mongo_collection = mongo_db[os.getenv("COLLECTION_NAME")]

# --------------------------------------------------
# PostgreSQL Connection
# --------------------------------------------------

pg_conn = psycopg.connect(
    host=os.getenv("PG_HOST"),
    dbname=os.getenv("PG_DATABASE"),
    user=os.getenv("PG_USER"),
    password=os.getenv("PG_PASSWORD"),
    port=os.getenv("PG_PORT")
)

# --------------------------------------------------
# Current Database
# --------------------------------------------------

current_db = "PostgreSQL"

# --------------------------------------------------
# Helper Functions
# --------------------------------------------------

def display_menu():

    print()
    print("======================================")
    print("Tarot Database Comparison CLI")
    print("======================================")
    print()

    print(f"Current Database: {current_db}")
    print()

    print("1. Retrieve Complete Reading")
    print("2. Retrieve Non-Standard Readings")
    print("3. Find Card Occurrences")
    print("4. Find Reversed Card Occurrences")
    print("5. Frequency Analysis")
    print("6. Switch Database")
    print("0. Exit")
    print()


def switch_database():

    global current_db

    if current_db == "PostgreSQL":
        current_db = "MongoDB"
    else:
        current_db = "PostgreSQL"

    print(f"\nSwitched to {current_db}")


# --------------------------------------------------
# Main Loop
# --------------------------------------------------

while True:

    display_menu()

    choice = input("Select Option: ")

    # ------------------------------------------
    # Option 1
    # ------------------------------------------

    if choice == "1":

        reading_id = int(
            input("Enter Reading ID: ")
        )

        if current_db == "PostgreSQL":

            result = pg_get_complete_reading(
                pg_conn,
                reading_id
            )

        else:

            result = mongo_get_complete_reading(
                mongo_collection,
                reading_id
            )

        print("\nResults:\n")
        pprint(result)

    # ------------------------------------------
    # Option 2
    # ------------------------------------------

    elif choice == "2":

        if current_db == "PostgreSQL":

            results = pg_get_non_standard_readings(
                pg_conn
            )

        else:

            results = mongo_get_non_standard_readings(
                mongo_collection
            )

        print("\nResults:\n")

        for row in results:
            pprint(row)

    # ------------------------------------------
    # Option 3
    # ------------------------------------------

    elif choice == "3":

        card_name = input(
            "Enter Card Name: "
        )

        if current_db == "PostgreSQL":

            result = pg_count_card_occurrences(
                pg_conn,
                card_name
            )

        else:

            result = mongo_count_card_occurrences(
                mongo_collection,
                card_name
            )

        print("\nResult:\n")
        pprint(result)

    # ------------------------------------------
    # Option 4
    # ------------------------------------------

    elif choice == "4":

        card_name = input(
            "Enter Card Name: "
        )

        if current_db == "PostgreSQL":

            result = pg_count_reversed_card_occurrences(
                pg_conn,
                card_name
            )

        else:

            result = mongo_count_reversed_card_occurrences(
                mongo_collection,
                card_name
            )

        print("\nResult:\n")
        pprint(result)

    # ------------------------------------------
    # Option 5
    # ------------------------------------------

    elif choice == "5":

        start_date = input(
            "Enter Start Date (YYYY-MM-DD): "
        )

        end_date = input(
            "Enter End Date (YYYY-MM-DD): "
        )

        if current_db == "PostgreSQL":

            result = pg_most_frequent_card(
                pg_conn,
                start_date,
                end_date
            )

        else:

            result = mongo_most_frequent_card(
                mongo_collection,
                start_date,
                end_date
            )

        print("\nResult:\n")
        pprint(result)

    # ------------------------------------------
    # Option 6
    # ------------------------------------------

    elif choice == "6":

        switch_database()

    # ------------------------------------------
    # Exit
    # ------------------------------------------

    elif choice == "0":

        print("\nGoodbye!")

        break

    else:

        print("\nInvalid Option")

# --------------------------------------------------
# Cleanup
# --------------------------------------------------

pg_conn.close()

mongo_client.close()