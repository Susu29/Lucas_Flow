# LucasFlow - Spotify End-to-End ETL Pipeline & Analytics (134k + records)

>**Note** : The original repository is kept private as its version history contains personal streaming data.  
>
> The file `git_log.txt` contains the history of previous commits from the original repository and is available upon request.

Spotify End-to-End ETL Pipeline

- End-to-end ETL data pipeline orchestrated via a Python script. 
- Dataset of 134,408 songs. 
- Batch processing of 27,464 unique tracks, 18,299 albums, 12,122 artists, via the Spotify REST API. 
- Automated OAuth 2.0 token management and API requests. 
- Handling of the API rates & highly nested JSON structures. 
- Implemented a data quality check that automates the review for any missing data. 
- Data cleaning & CSV, SQL exports in Pandas. 
- Interactive PowerBI dashboard.

The project orchestration logic is documented in **orchestrator.py**
## Spotify API modifications - 11/02/2026 ##

As of the 11th February 2026, Spotify is significantly restricting the use of its API.

The changes are quite dramatic, withdrawing a lot of accessible data, and for what affect the most this project, limiting batch querying. Requests must now be made 1 by 1, instead of a previous maximum of 50 per request. 

Due to the new API rates, the querying time would go from around 40 min to 30 hours for my dataset, which is not something conceivable for the regular user.

https://developer.spotify.com/blog/2026-02-06-update-on-developer-access-and-platform-security

## Screenshots ##

#### Main dashboard
![main_dashboard](readme_image/main_dashboard.png)
#### Live scatter chart with Tracks/Artists/Albums parameter
![scatter_chart](readme_image/scatter_chart.png)
#### Genre Evolution : 100% Stacked Area Chart 
![genre_evolution](readme_image/genre_evolution.png)
#### Schema
![schema](readme_image/schema.png)


## Why this project ?

The idea for this project emerged while watching the scenery and listening to music on a Sri Lankan train. I realised that my musical tastes had changed a lot over the past few years, especially since the beginning of my trip.

After researching the Spotify API, I understood that answering this question would also make an excellent project from a technical viewpoint, allowing me to build an automated pipeline and use a relational SQL schema with multiple tables.
## Data pipeline 

- Transformation of the raw JSON files from Spotify "Get your data"
- Request tracks information to the API with an automated process
- Process in batches of 50 the API requests, write in batches of 1 000 to the CSV status file.
- From the tracks information, create a track/artist link table
- From the tracks information, create two distinct CSV files, with a unique list of artists ID and albums ID
- From those newly made lists, query each artists & albums information
- All important columns are filtered by Pandas.
- Create a SQLite database containing : tracks, albums, artists, link table & streaming history, 
- Load data into PowerBI via a folder path parameter.


## How It's Made

**Tech used:** Python, Pandas, Requests, SQLite, PowerBI

Python has been used for the script. It notably uses Pandas for the treatment of the data in the form of DataFrames, including the transformation and the export to CSV/SQLite3 from JSON formats.

The module requests have also been used a lot to interact with the API.

Finally, the final files are imported to PowerBI, where an interactive dashboard has been made.


## Lessons Learned & Difficulties

Running a MacBook M1 with 8GB of RAM, my hardest lesson learned was that running PowerBI on a local Windows VM machine with 4GB of RAM was definitely not a great idea. But also the only one that was really possible, as I was travelling to places without a good internet connection.

Fortunately, it also forced me to apply the hard way what I've learnt on how to optimize PowerBI performances. (Best type of file to import, how to reduce the data volume, how to optimise DAX queries...)

Another big challenge at the beginning of the project was to understand the data structure of the JSON given by the Spotify API, with countless nested lists and dictionaries. One year later, it now seems fairly easy to understand.

Having refined the project in February 2026 (for context, I've worked on this project in May 2025), it also showed me a lot of progress in terms of "architecture" thinking : making good file names, good function names, defining a clear & structured logic, commenting, refactoring, etc...

## How to run 

### Step 1 : Download your Spotify streaming history. 

You can achieve this step by going to the weblink below and request the data of your Spotify streaming history. 

A few days after the request, you will receive a mail with the JSON files.
https://www.spotify.com/us/account/privacy/

### Step 2 : Put all the JSON files in the "raw_files" folder of the project 

### Step 3 : Get your Spotify API credentials

You need to create a Spotify developer account. It might sound scary, but the process is very easy and can be achieved in less than 5 minutes. Just follow the link below :

https://developer.spotify.com/documentation/web-api

### Step 4 : Write your credentials in token_manager.py

At the top of the token_manager.py file, locate those two lines :

*CLIENT_ID = os.getenv("API_CLIENT_ID")*
*CLIENT_SECRET = os.getenv("API_CLIENT_SECRET")*

Replace them with your new credentials : 

*CLIENT_ID = ("your_own_client_id)*
*CLIENT_SECRET = ("your_own_client_id")*

Note : Those credentials must remain private ! Do not share them under any circumstances. 
### Step 5 : Run orchestrator.py

From this moment, the whole process is automated. 
The duration of the operation is around 30 minutes per 100 000 tracks. 
### Step 6 : Change the parameter in PowerBI

Finally, open the PowerBI template file. It will prompt you for a folder path. Point the path to your "result_files" folder and click on load.

### Step 7 : Enjoy your personalised PowerBI dashboard 