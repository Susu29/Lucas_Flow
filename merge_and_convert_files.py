import json
import pathlib
import natsort
import pandas as pd
pd.set_option("display.max_columns", None) # Used for analysis

# While this file was originally made, it would first export a merged JSON file.
# Then i've realised that my poor PowerBI running on a Windows VM running with 4GB of ram would struggle with JSON files.
# So I made a CSV conversion function. (For whatever reason & despite lot of efforts PBI on my VM wouldn't work with any SQL db)
# Probably linked to the fact that the VM emulator was a bit "messy", the pluggins wouldn't install properly)
# In 2026 i decide to keep CSV as a source file to have some projects that uses SQL, others that uses CSV
# However, i've modified the script to only store the merged JSON in RAM, as those files would be duplicated, and are not so light.

def merge_files(media_type):
    # Fetch all files of (media_type)_data_json. Store in ram the merged JSON file
    path = pathlib.Path.cwd()
    files = path.glob(f'result_files/batch_{media_type}_results/{media_type}_data_*.json')
    merged_dataset = {}
    for file in natsort.natsorted(files):
        # Natsort so numbers are treated "numerically". With regular search it goes like 1 --> 11 --> 2 --> 3
        with open(file, "r") as my_file:
            file_data = json.load(my_file)
            merged_dataset.update(file_data)
    print(f'Files merged with {len(merged_dataset)} unique {media_type} recorded. Stored in RAM for CSV conversion')
    return merged_dataset
    

def verify_media_gap(media_type, merged_dataset):
    # Verify there's no gap in the ID list of the media
    # Helpful to locate big "void"
    gap = 0
    keys_list = list(merged_dataset.keys())
    keys_list = [int(i) for i in keys_list]
    for i in range(len(keys_list) - 1):
        # Compare that there's not a gap.
        if keys_list[i] + 1 != keys_list[i+1]:
            gap += 1
            print(f'The key {keys_list[i]+1} is missing, and the following might too !')
    print(f"{media_type} gap analysis ended with {gap} error(s)")

def verify_id_matching(media_type, merged_dataset):
    # Verify that all the id in the merged media files are on "ID" files. Add the column "match" on the ID CSV
    # Make a set of id from the merged CSV
    media_id_set = set()
    for media in merged_dataset:
        media_id_set.add(merged_dataset[str(media)]["id"])
    # Now compare the set with the ID CSV and add the column "match"
    missing_id = []
    df = pd.read_csv(f'result_files/{media_type}_id.csv', sep= ";")
    df["matching"] = ""
    for i in range(len(df)):
        index = df.loc[i, f'{media_type}_id']
        if index in media_id_set:
            df.loc[i, "matching"] = "Match"
        else:
            df.loc[i, "matching"] = "Unmatched"
            missing_id.append([df.loc[i, f'{media_type}_id']])
    df.to_csv(f'result_files/{media_type}_id.csv', sep = ";", index=False)
    print(f'There are {len(missing_id)} unmatched {media_type} between the merged JSON and the CSV file : {missing_id}')

def medias_to_csv(media_type, merged_dataset):
    # From the merged JSON stored in memory, create a CSV file of the respective type.
    df = pd.json_normalize(merged_dataset.values(), sep = ";") 
    if media_type == "tracks":
    # Creates the link_table between tracks & artists (As this is not a one to one relation)
    # Doing in pandas because the link_table only evolves with new tracks/artists. So this script will always be involved
    #===========================================================================#
        link_table_df = df[['id','artists']]
        link_table_df = link_table_df.explode('artists')
        link_table_df['artists'] = link_table_df['artists'].str['id']
        link_table_df.rename(columns = {'id' : 'track_id', 'artists' : 'artist_id'}, inplace = True)
        link_table_df.to_csv(f'result_files/track_artist_link_table.csv', sep = ";", index=False)
        print("Successfully created Track/Artist link table ")
    #===========================================================================#
    # Pre-Select of DF fields. Taking the decision to do it in Pandas instead of PBI as it reduces the file size by 90%.
    # df.memory_usage has been very helpful to identify the "outsiders" in term of column memory (Hi available_markets)
    # Not filtering rows i might use one day for whatever reason
    # With my poor Windows VM with 4gb of ram, size & performance > user flexibility.
        df = df.drop(['available_markets','disc_number','is_local','preview_url','type','album;album_type',
        'album;artists', 'album;available_markets',
        'album;external_urls;spotify', 'album;href', 'album;images',
        'album;name', 'album;release_date', 'album;release_date_precision',
        'album;total_tracks', 'album;type', 'album;uri', 'artists', 'uri', 'href'], axis=1)

    elif media_type == "albums":
        df = df.drop(['available_markets', 'genres', 'tracks;items', 'tracks;previous', 
                        'tracks;offset', 'tracks;total', 'tracks;limit', 'artists', 'href', 'uri','type'], axis=1)

    elif media_type == "artists":
        df = df.drop(['href', 'uri', 'followers;href', 'type'], axis=1)

    df.to_csv(f'result_files/unique_{media_type}_data.csv', sep = ";", index=False)
    print(f'Succesfully converted JSON {media_type} to CSV')
        
def main(media_type):

    task_map = {
    "tracks": ["tracks"],
    "albums" : ["albums"],
    "artists" : ["artists"],
    "albums_artists" :["albums", "artists"],
    "all" : ["tracks", "albums", "artists"]
    }

    if media_type not in task_map:
        print("Media type is incorrect. Valid media types : [tracks, albums, artists, albums_artists, all]")
        return

    for media in task_map[media_type]:
        print(f"Processing : {[media]}")
        merged_dataset = merge_files(media)
        print(f'Now processing the data integrity audit of {[media]}')
        verify_media_gap(media, merged_dataset) 
        verify_id_matching(media, merged_dataset)
        medias_to_csv(media, merged_dataset)
    if media_type == "tracks":
    # Only one function from make_artist_albums_id needs the merged_argument which will always be track
    # I'm realising that my recent 2026 update of choosing to only export CSV files and not JSON files added a small layer of complexity for the ID building
        return merged_dataset

if __name__ == "__main__":
    pass