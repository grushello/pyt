import argparse
import os
from csv_parser import parse_csv
from query_handler import run_queries

# parse CSV folder
def parse_folder(folder_path):
    for file in os.listdir(folder_path):
        if file.lower().endswith(".csv"):
            print(f"Parsing {file}...")
            parse_csv(os.path.join(folder_path, file))


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("-i", "--input",)
    parser.add_argument("-d", "--directory")
    parser.add_argument("-j", "--jsondb")
    parser.add_argument("-q", "--query")
    parser.add_argument("-o", "--output", default="db.json")

    args = parser.parse_args()

    db_file = args.output

    # CSV file or directory
    if args.input:
        parse_csv(args.input)

    if args.directory:
        parse_folder(args.directory)

    # loading json db
    if args.jsondb:
        print(f"Using existing DB: {args.jsondb}")
        db_file = args.jsondb

    #query
    if args.query:
        result_file = run_queries(query_file=args.query, db_file=db_file)
        print("Query results saved to:", result_file)

if __name__ == "__main__":
    main()
