import pathlib
import json
import pandas as pd

# This program only apply to the raw files (straight from spotify)
# Make a CSV with only ID out of them. As well as a merged CSV.

def get_files(): 
    # Select all the appropriate files in the cwd. Is used in file_merging
    path = pathlib.Path.cwd()
    files = path.glob("raw_files/Streaming_History_*.json")
    return sorted([file for file in files])

def make_id_and_streaming_csv(file_listing):
    # Put all JSON streaming_history files into a list
    all_data = []
    for file in file_listing:
        with open(file, "r", encoding="utf_8") as my_file:
            all_data.extend(json.load(my_file))

    # Create the merged spotify history CSV
    df = pd.json_normalize(all_data)
    df.to_csv("result_files/unique_streaming_history_data.csv", sep=";", index=False)
    print("Successfully updated file : unique_streaming_history_data.csv")

    # Create the unique track ID CSV
    id_df = pd.DataFrame({"tracks_id":df["spotify_track_uri"].str[14:].dropna().drop_duplicates()})
    id_df["status"] = ""
    id_df.to_csv("result_files/tracks_id.csv", sep=";", index=False)
    print("Successfully updated file : tracks_id.csv")
def main():
    directory = get_files()
    make_id_and_streaming_csv(directory)

if __name__ == "__main__":
    main()