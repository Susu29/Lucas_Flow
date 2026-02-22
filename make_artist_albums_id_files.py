import json
import pandas as pd
import merge_and_convert_files
def make_artist_or_album_csv(media_type, merged_tracks_id):
### Make a csv with all artist or albums ID out of the unique track data file
    media_id_set = set()
    data = merged_tracks_id
    for track_unit in data:
        if media_type == "artists":
            track_artists = data[track_unit]["artists"]
            for artist in track_artists:
                media_id_set.add(artist["id"])
        elif media_type == "albums":
            media_id_set.add(data[track_unit]["album"]["id"])
    media_id_list = sorted(list(media_id_set))

    df = pd.DataFrame(media_id_list, columns = [f'{media_type}_id'])
    df["status"] = ""
    df.to_csv(f'result_files/{media_type}_id.csv', sep=";", index=False)
    print(f'{media_type.capitalize()} ID CSV Updated')

def main(media_type):
    # Since i've updated the script to rather keep the JSON file in RAM rather than exporting it, this script now call the JSON merging script.
    # --> This fuction will use the JSON in memory via the media_dataset variable that's obtained my merging the JSON files via merge_and_convert_files call
    merged_tracks_id = merge_and_convert_files.main("tracks")
    if media_type not in ["albums", "artists", "albums_artists"]:
        print("Media type is incorrect. Valid media types : [albums, artists, albums_artists]")
    if media_type == "albums_artists":
        make_artist_or_album_csv("artists", merged_tracks_id)
        make_artist_or_album_csv("albums", merged_tracks_id)
    else:
        make_artist_or_album_csv(media_type, merged_tracks_id)


if __name__ == "__main__":
    main("albums")