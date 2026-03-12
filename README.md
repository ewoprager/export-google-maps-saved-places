A python script to convert tables of Google Maps URLs to KML for importing into other map software such as Organic Maps.

The input must be a directory of .csv files, with the following headers:
- `Title`
- `Note`
- `URL`

This is consistent with the format Google exports your Saved Places in if you do this:
1. Go to [Google Takeout](https://takeout.google.com/settings/takeout?pli=1)
2. Deselect all items, then select the category called "SAVED" . (Do not select anything from Maps).
3. Download the .zip file and unpack it.

The output will be a directory of .kml files, one for each .csv in the input directory, named correspondingly.

Requires a Google Cloud API key, with the GeoCoding API enabled: https://developers.google.com/maps/documentation/geocoding/overview.

## Usage

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py "YOUR GOOGLE API KEY" "/path/to/directory/of/.csv files"
```