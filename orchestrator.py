import select_raw_files
import request_media_data
import merge_and_convert_files
import make_artist_albums_id_files
import make_sql

separator = ("-" * 50)

# This file orchestrate the ETL pipeline

# 1) Transform : select_raw_files
# Merge all raw files (listenning history) obtained from spotify personal data requests into a single CSV file with distinct tracks. 
# This merged file only contains the ID of the tracks, to be able to request informations to the API. (tracks_id.csv)
# Also create a merge streaming history CSV file
print(f"{separator}\nSTEP 1 - Merge all raw files\n{separator}")
select_raw_files.main()

# 2) Extract & Transform : request_media_data
# From the previously merged CSV file, requests all tracks informations to the API and store them in JSON (batch of 1000) - (batch_xxx_results)
# Also update the CSV file status for each track.
# API Authentification is managed by calling the script token_manager
print(f"{separator}\nSTEP 2 - Request tracks informations\n{separator}")
request_media_data.main("tracks")

# 3) Transform : make_artist_albums_id_files
# This step initiate by calling merge_and_convert_files. Which makes a unique CSV file of all the tracks data collected in the previous step
# The call of merge_and_convert_files also creates a track/artist link table
# Then makes two CSV files, one with each ID of distinct albums, the other for the artists. (xxx_id.csv)
print(f"{separator}\nSTEP 3 - Make Albums & Artists unique ID CSV \n{separator}")
make_artist_albums_id_files.main("albums_artists")

# 4) Extract : Repeat step 2, but with album and artists from the CSV edited in step 3.
print(f"{separator}\nSTEP 4 - Request albums & tracks informations\n{separator}")
request_media_data.main("albums_artists")

# 5) Transform : Merge all batch files of artist & albums into a respective CSV, with an included audit of data integrity
print(f"{separator}\nSTEP 5 - Create unique CSV for Artists & Albums \n{separator}")
merge_and_convert_files.main("albums_artists")

# 6) Transform : Uses all usefull files (Streaming History raw files, unique_xxx_data.csv, as well as the track/artist link tables
# To make a SQLite 3 database.
print(f"{separator}\nSTEP 6 - Create database\n{separator}")
make_sql.main()