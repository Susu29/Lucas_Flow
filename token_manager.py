import requests
import json
import time
import os
import pathlib
from dotenv import load_dotenv 

# This file handle all the token logic. get_or_refresh_token call request_new_token if request to spotify API is needed

# This part hold the .env secrets
load_dotenv()
CLIENT_ID = os.getenv("API_CLIENT_ID")
CLIENT_SECRET = os.getenv("API_CLIENT_SECRET")
TOKEN_PATH = pathlib.Path("result_files/token_answer.json") 

def get_or_refresh_token():
    try:
    # Check if token valid. Return value if yes. 
        with open(TOKEN_PATH, "r") as my_file:
            token_file = json.load(my_file)
            time_delta = time.time() - token_file["timestamp"]
            if time_delta < token_file["data"]["expires_in"]:
                print(f'Remaining seconds with actual token : {token_file["data"]["expires_in"] - time_delta:.0f}')
                return token_file["data"]["access_token"]
    # At this point the token is considered unvalid. Now calling request_new_token()
    except (FileNotFoundError):
        pass
    print("Requesting new token")
    if request_new_token():
        with open(TOKEN_PATH, "r") as my_file:
            token_file = json.load(my_file)
            print(f' New token : {token_file["data"]["access_token"]}')
            return token_file["data"]["access_token"]

def request_new_token():
# Makes a request to obtain spotify token. 
# Called from other files so don't use this one directly except for texting
    url = 'https://accounts.spotify.com/api/token'
    data = {'grant_type' : 'client_credentials',
            'client_id' : CLIENT_ID,
            'client_secret' : CLIENT_SECRET}

    response = requests.post(url, data=data)
    print(response)
    # Error protection
    if response.ok:
        token_data = {
            "data" : response.json(),
            "timestamp" : time.time()}
        with open(TOKEN_PATH, 'w', encoding = 'utf-8') as my_file:
                json.dump(token_data, my_file)
        return True
    else:
        print("There was an error in the response. Token not updated")
        return False

if __name__ == "__main__":
    pass