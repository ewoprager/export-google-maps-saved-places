import sys
import csv
import re
import time
import requests
import xml.etree.ElementTree as ET
from pathlib import Path

API_KEY = sys.argv[1]
CSV_DIR = sys.argv[2]
OUTPUT_DIR = "kml_output"
Path(OUTPUT_DIR).mkdir(exist_ok=True)


def extract_cid(url):
    m = re.search(r"1s0x[0-9a-fA-F]+:(0x[0-9a-fA-F]+)", url)
    if m:
        return m.group(1)
    return None


def coords_from_cid(cid):
    endpoint = "https://maps.googleapis.com/maps/api/place/details/json"
    params = {"cid": cid, "key": API_KEY}
    r = requests.get(endpoint, params=params)
    data = r.json()
    if "result" in data and "geometry" in data["result"]:
        loc = data["result"]["geometry"]["location"]
        return loc["lat"], loc["lng"]
    return None


for csv_file in Path(CSV_DIR).iterdir():
    if csv_file.suffix != ".csv":
        continue
    folder_name = csv_file.stem

    # Create KML root
    kml = ET.Element("kml", xmlns="http://www.opengis.net/kml/2.2")
    doc = ET.SubElement(kml, "Document")
    ET.SubElement(doc, "name").text = folder_name
    folder = ET.SubElement(doc, "Folder")
    ET.SubElement(folder, "name").text = folder_name

    with open(csv_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            title = row.get("Title", "").strip()
            note = row.get("Note", "").strip()
            url = row.get("URL", "").strip()
            if not url or not title:
                continue

            cid = extract_cid(url)
            if not cid:
                print("CID not found:", title)
                continue

            coords = coords_from_cid(cid)
            if not coords:
                print("Failed to fetch coords:", title)
                continue

            lat, lon = coords
            placemark = ET.SubElement(folder, "Placemark")
            ET.SubElement(placemark, "name").text = title
            ET.SubElement(placemark, "description").text = note
            point = ET.SubElement(placemark, "Point")
            ET.SubElement(point, "coordinates").text = f"{lon},{lat},0"

            print("Added:", title)
            time.sleep(0.1)

    # Write KML per CSV
    output_file = Path(OUTPUT_DIR) / f"{folder_name}.kml"
    tree = ET.ElementTree(kml)
    tree.write(output_file, encoding="utf-8", xml_declaration=True)
    print("KML written to:", output_file)
