import duckdb
import os
from config import CSV_FOLDER_PATH

#Load all CSVs into DuckDB once
con = duckdb.connect(database=":memory:")

def register_all_csvs():
    for table_name in ["customers","policies","claims","payments","vehicles"]:
        csv_path = os.path.join(CSV_FOLDER_PATH,f"{table_name}.csv")
        con.execute(f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM read_csv_auto('{csv_path}')")

register_all_csvs()

def fetch_data(query:str)-> list[dict]:
    try:
        print("Executing SQL on DuckDB:\n",query)
        result = con.execute(query).fetchall()
        columns = [desc[0] for desc in con.description]
        return [dict(zip(columns,row)) for row in result]
    except Exception as e:
        print("Error during fetch_data:",e)
        return[]