import requests
import csv
import urllib3

urllib3.disable_warnings()

INFOBLOX_URL = "https://ipam.medtronic.com/ui/"
USERNAME = "mathak2"
PASSWORD = "Researchpaper*7^"

INPUT_FILE = "servers.txt"
OUTPUT_FILE = "infoblox_dns_report.csv"

def search_infoblox(value):
    results = []

    queries = [
        f"{INFOBLOX_URL}/record:host?name~={value}",
        f"{INFOBLOX_URL}/record:host?ipv4addr={value}",
        f"{INFOBLOX_URL}/record:a?name~={value}",
        f"{INFOBLOX_URL}/record:a?ipv4addr={value}",
        f"{INFOBLOX_URL}/record:ptr?ptrdname~={value}",
    ]

    for url in queries:
        response = requests.get(
            url,
            auth=(USERNAME, PASSWORD),
            verify=False
        )

        if response.status_code == 200:
            for item in response.json():
                results.append(item)

    return results

with open(INPUT_FILE, "r") as file:
    servers = [line.strip() for line in file if line.strip()]

with open(OUTPUT_FILE, "w", newline="") as csvfile:
    fieldnames = ["Search_Value", "Record_Type", "Name", "IP_Address", "View", "Zone"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for server in servers:
        records = search_infoblox(server)

        if not records:
            writer.writerow({
                "Search_Value": server,
                "Record_Type": "Not Found",
                "Name": "",
                "IP_Address": "",
                "View": "",
                "Zone": ""
            })
        else:
            for record in records:
                writer.writerow({
                    "Search_Value": server,
                    "Record_Type": record.get("_ref", "").split("/")[0],
                    "Name": record.get("name", record.get("ptrdname", "")),
                    "IP_Address": record.get("ipv4addr", ""),
                    "View": record.get("view", ""),
                    "Zone": record.get("zone", "")
                })

print(f"Report generated: {OUTPUT_FILE}")