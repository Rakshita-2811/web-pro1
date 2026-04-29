import pandas as pd
from database import create_connection

def load_data():
    df = pd.read_csv("../data/sample_data.csv")

    conn = create_connection()
    df.to_sql("campaign", conn, if_exists="replace", index=False)

    conn.close()
    print("Data loaded successfully!")