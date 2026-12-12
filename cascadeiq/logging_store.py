import duckdb
from pathlib import Path
def log_prediction(query,intent,confidence,route,db_path=Path("cascadeiq_runs.duckdb")):
    con=duckdb.connect(str(db_path))
    try:
        con.execute("""CREATE TABLE IF NOT EXISTS predictions(
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP, query VARCHAR,
        intent VARCHAR, confidence DOUBLE, route VARCHAR)""")
        con.execute("INSERT INTO predictions(query,intent,confidence,route) VALUES(?,?,?,?)",
                    [query,intent,confidence,route])
    finally:
        con.close()
