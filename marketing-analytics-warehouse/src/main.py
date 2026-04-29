from database import create_table
from etl import load_data
from analysis import analyze

def main():
    create_table()
    load_data()
    analyze()

if __name__ == "__main__":
    main()
    