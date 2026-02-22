General :
    - Make the file names more explicit (Extract, Transform, Load)
    - Made the functions, variable name more explicit
    - Make requirements
    - Adjust my comments habits. Turning ### into #

First file : select_files --> select_raw_files

    - Function create_directory() --> Deleted
        I remember making this function just for practicing glob & path. There's not really an use for it as the only
        thing it does is putting the files at the root into raw_files. But it doesn't matter for the user to drop the raw files in root or a precreated folder "raw_files"
        --> Deleted function

    - Function files_directory() --> get_files()
        Ok, select all the files with glob and make a list out of it.That list is then used for files_merging which itelf makes a dict.
        --> Now only inside raw_files folder (easier for debugging)
        --> Also include the video file that was previously forgotten. (Video = Music + video streaming of the song). Exactly same data structure.

    - Function files_merging() --> REPLACED BY make_id_and_streaming_csv
        Using all the selected files, merge them. Make a dict out of it.

        I don't exactly remember what i had in mind while building this function but i think i've thought i would make use of artist, name, and album with this file somehow ?
        Turn out I only use the keys of the dict which is the spotify track id.
        I'll rather convert this into a set of ID.
        UPDATE: In 2025, I originally thought the ID was present on the raw files, but it's the "string" albums & artists. So not really reusable. That's why i've then made the artists_and_albums_idbuilding
        --> Replaced into make_id_and_streaming_csv that build two csv, one with the unique ID of all the tracks, and one with a merged streaming history

    - Function create_id_csv_pandas() --> REPLACED my make_id_and_streaming_csv
        Create a csv based on the keys list.
        I have to adapt this so it uses the modifed set from the previous function
        --> Simplified the function
        --> Also added the string cut [:14] on this step. Why do it later ?
        --> Precised dtype of "status" as pd without the dtype for it will be deprecated soon

    - def create_unique_csv() --> main()
        This one is the file orchestrator. 
        Might want to use a more specialized tool for it but it shouldn't be my priority right now.
        --> Just adapted to the renaming of the functions


Second file : media_data_request --> request_media_data

    - Function call_token()
        Automated system to get & refresh the token to access the spotify API.
        Logic seems good, but should be implemented in the get_token file. Not in this one
        I think the get_token, should handle all the token logic and only return token as a value
        --> Ok deleted from this file. The function is now called from token_manager.py which handle all the logic

    - Function process_media_updates() --> get_media_data()
        --> 
        - Cut the formatting for tracks ID [14:] as it was hard to understand in this file context.
        - Now in the first step in select_files.py. Much easier to understand.
        - Stopped printing a line for every single ID treated. Now print the batch in this format : Elements 3201 to 3250 : OK
        - Other refinements

    - Function file_writing --> Deleted
        --> Is an orchestrator for 2 functions... wanted to divide the logic but this makes it harder to read

    - Function json_writing --> write_json
        --> Write json files by batch of 1000

    - Function csv_writing --> write_csv_status
        Update the status on the media list of id
        --> Instead of writing every 50 entry, it now updates every 1000.
        --> The csv_data was never emptying itself. Updated it

    - Function main --> Allowed a new value of albums_artists

Third file : artists_and_albums_idbuilding --> make_artist_albums_id_file
    - Extract distinct ID for albums & artists from the track files. Make a CSV with a list of ID.
    --> No changes

Fourth file : matching_data_check() --> merge_and_convert_files
    --> Modified the whole structure so the merged JSON stays in RAM. Only the CSV file get exported
    --> Correction of few bugs
    --> Now able to process all media with a single input

    - Function one_file --> merge_files()
    Merge all json tracks_data files into a single one. 

    - Function find_missing_track --> verify_media_gap 
    Check if there's a logical numeric on the list of ID (1, 2, 3, ---5---, 6, 7)
    --> Added a list comprehension for the int() conversion. More readable

    - Function matching_id_set --> verify_id_matching()
    - Verify that all the id in the "expanded" media files are on "ID" files. Add the column "match" on the ID CSV
    -->
    - Cut the formatting for tracks ID [14:] as it was hard to understand in this file context.
    - Now in the first step in select_files.py. Much easier to understand.
  
    - Function tracks_to_csv --> media_to_csv
    From a merged JSON in memory, prepare the CSV to export. 
    Slightly modified the structure. Also now filter more columns before import to PowerBI

    - Function artists_to_csv()
      Named artists but was used for artists & albums
    --> Modified & merged with tracks_to_csv

Fifth file : creating_sql --> create_sql

    Function csv_to_sql()
    Handle the creation of the DB. Previously also created the merged streaming history CSV.

    Function json_to_sql() --> DELETED 
    - Deplaced the creation of the unique streaming history CSV to the select_raw_files scrypt. Previously in this file because i remember 
    i was running out of time last year but wanted to finish the project so I put it here even if it didn't lot of sense as long as it was working

Token File : get_token --> token_manager. DONE
    - Ask API for token without much logic
    --> Renamed file name from get_token to token_manager
    --> Also renamed function names
    --> Previously only "dumbly" asked for a token
    --> Now cover the whole logic that was previously is media_data_request in the function get_or_refresh_tojen
    --> Added a protection mechanism for error linked to bad response from API
    --> Not very usefull but adapted the expiring time so instead of a fixed value, it now read the expiring time from the JSON returned by API
    --> Added .env variable instead of hard coding the value into the file
    --> Added TOKEN_PATH as a var
    --> Changed the list with API data + timestamp into a dict for more readability