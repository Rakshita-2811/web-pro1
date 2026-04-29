import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

def analyze():
    conn = sqlite3.connect("marketing.db")

    query = "SELECT channel, SUM(clicks) as total_clicks FROM campaign GROUP BY channel"
    df = pd.read_sql(query, conn)

    print(df)

    # Plot
    plt.bar(df['channel'], df['total_clicks'])
    plt.title("Total Clicks per Channel")
    plt.savefig("../outputs/chart.png")
    plt.show()

    conn.close()