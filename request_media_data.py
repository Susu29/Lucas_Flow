import json
import requests
import pandas as pd
import time
import tempfile
import os
from token_manager import get_or_refresh_token

def get_media_data(media_type): 
    # Go through the CSV track and update it status. Also store the data for the batch writing
    # Three media_type : tracks, albums, artists
    token = get_or_refresh_token()
    update_frequency = 50
    if media_type == "albums":
        # Spotify API rules limit the album fetching at 20.
        update_frequency = 20
    csv_data = []
    df = pd.read_csv(f'result_files/{media_type}_id.csv', delimiter=";")
    media_request_list = []
    for i in range(len(df)):
        # Looking for "status" empty values.
        if pd.isna(df.loc[i, 'status']):
            tracker = i
            # Fetch the ID value and add it to the request_list 
            media_id = df.loc[i, f'{media_type}_id']
            media_request_list.append(media_id)
            if len(media_request_list) == update_frequency or tracker == len(df) - 1:
                # Format the list into a string to send as a request to the API
                media_request_string = ",".join(media_request_list)
                response = api_request(media_request_string, token, media_type)
                print(response)
                # Use the response and put it into a dict
                response_json = response.json()[media_type] #[media_type] because of the structure of JSON given by the API, where's a artist "level" include all data for exemple
                response_dict = {}
                for index, media_data in enumerate(response_json):
                    # Media_index calculate the position in the ID CSV file. 
                    media_index = tracker - len(response_json) + index + 1 # Probably could have just made a lookup into right data to make it look cleaner but well... it works ? And is probably even more efficient actually
                    response_dict[media_index + 1] = media_data # +1 So JSON ID is coherent with CSV placement. (CSV has header, dict dosen't)
                    csv_data.append([media_index, response.status_code])
                write_json(response_dict, tracker, media_type)
                
                print(f'{media_type} {max(1,tracker - update_frequency + 2)} to {tracker + 1} : OK')
                media_request_list = []
                if len(csv_data) == 1000 or tracker == len(df) - 1:
                    update_csv_status(csv_data, df, media_type)
                    csv_data = []
                time.sleep(0.5)

def api_request(track, token, media_type):
    # Ask spotify for the data - 3 media_type input possible : 
    # Albums, tracks, artists
    media_type = media_type.lower()
    if media_type == "tracks":
        url = 'https://api.spotify.com/v1/tracks?ids='
    elif media_type == "artists":
        url = 'https://api.spotify.com/v1/artists?ids='
    elif media_type == "albums":
        url = "https://api.spotify.com/v1/albums?ids="
    headers = {'Authorization' : 'Bearer ' + token}
    response = requests.get((url+track), headers = headers)
    #print(response)
    #print(response.json())
    return response
     
def write_json(response_dict,tracker, media_type):
    # Write DATA in JSON (batch of 50, file of 1000) 
        filename = f'result_files/batch_{media_type}_results/{media_type}_data_{tracker//1000}.json'
        try:
            with open(filename, 'r', encoding='utf-8') as my_file:
                data = json.load(my_file)
        except:
                data = {}
                print("Creating new JSON batch file...")
        data.update(response_dict)
        with open(filename, 'w', encoding='utf-8') as my_file:
            json.dump(data, my_file, indent=2)

def update_csv_status(csv_data, df, media_type):

    # Update the status on the media list of id.
    for media_data in csv_data:
        index = media_data[0]
        status = media_data[1]
        df.loc[index, 'status'] = status
    with tempfile.NamedTemporaryFile('w', suffix='.csv', delete=False) as temp_file:
    # Tempfile to make it as a transaction. Avoiding data loss/corruption of the file
        df.to_csv(temp_file.name,mode = 'w', sep=";", index=False)
        file_name = f'result_files/{media_type}_id.csv'
    os.replace(temp_file.name, file_name)
    
def main(media_type):
    if media_type not in ["tracks", "albums", "artists", "albums_artists"]:
        print("Media type is incorrect. Valid media types : [tracks, albums, artists, albums_artists]")
    elif media_type == "albums_artists":
        get_media_data("albums")
        get_media_data("artists")
    else:
        get_media_data(media_type)

if __name__ == "__main__":
    pass