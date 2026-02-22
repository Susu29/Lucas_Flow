import pandas as pd
import sqlite3
import json
import pathlib

# Create or update a full sqlite DB with this script

def csv_to_sql(media_type):
    ### For artists, tracks, albums
    connector = sqlite3.connect("result_files/spotify_db.db")
    PATH = f'result_files/unique_{media_type}_data.csv'
    if media_type == "link_table":
        PATH = 'result_files/track_artist_link_table.csv'
    with open(PATH, "r") as my_file:
        df = pd.read_csv(my_file, sep = ";")
        df.to_sql(name = media_type, con= connector, if_exists="replace")
        print(f'Succesfully converted {media_type} to SQL')

def main():
    print("Processing the database update..")
    for media_type in ["artists", "tracks", "albums", "link_table", "streaming_history"]:
        csv_to_sql(media_type)
    
    print("Database Fully Updated")

if __name__ == "__main__":
    pass








