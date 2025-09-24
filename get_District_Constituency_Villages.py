import requests
import json
import csv

with open("ConstituencyWiseBoothsDetails.csv", "a", newline="") as csvfile:
    csv_writer = csv.writer(csvfile)
    csv_writer.writerow(["STATE", "DISTRICT NO", "DISTRICT VALUE", "DISTRICT CODE", "ASSEMBLY NO.", "ASSEMBLY NAME", "PART ID", "PART NUMBER", "PART NAME"])

#url = "https://gateway-voters.eci.gov.in/api/v1/common/districts/S01"
url = "https://gateway-voters.eci.gov.in/api/v1/common/districts/S01"

payload = {}
headers = {
  'Cookie': 'cookiesession1=678B287E1365041DED830067BA3003AF'
}

json_dist_array  = requests.request("GET", url, headers=headers, data=payload)
dist_data = json_dist_array.json()

for dist_val in dist_data:
    dist_val['state']
    dist_val['districtNo']
    dist_val['districtValue']
    dist_val['districtCd']

    # CONSTITUENCY DATA
    constituency_url = "https://gateway-voters.eci.gov.in/api/v1/common/acs/" + dist_val['districtCd']

    payload = {}
    headers = {
    'Cookie': 'cookiesession1=678B287E1365041DED830067BA3003AF'
    }

    json_const_array = requests.request("GET", constituency_url, headers=headers, data=payload)
    const_data = json_const_array.json()

    for const_val in const_data:
        # print(
        #     dist_val['state'],' ',   
        #     dist_val['districtNo'],' ',    
        #     dist_val['districtValue'],' ',    
        #     dist_val['districtCd'],' ',
        #     const_val['asmblyNo'],' ',
        #     const_val['asmblyName'])
        
        # Villages
        booths_url = "https://gateway-voters.eci.gov.in/api/v1/printing-publish/get-part-list"

        booths_payload = json.dumps({
        "stateCd": "S01",
        "districtCd": dist_val['districtCd'],
        "acNumber": const_val['asmblyNo']
        })
        headers = {
        'Content-Type': 'application/json',
        'Cookie': 'cookiesession1=678B287E1365041DED830067BA3003AF'
        }

        json_booths_array = requests.request("POST", booths_url, headers=headers, data=booths_payload)
        booths_data = json_booths_array.json()

        for booths_val in booths_data['payload']:
            o_state = dist_val['state']   
            o_districtNo = dist_val['districtNo']   
            o_districtValue = dist_val['districtValue']    
            o_districtCd = dist_val['districtCd']
            o_asmblyNo = const_val['asmblyNo']
            o_asmblyName = const_val['asmblyName']
            o_partId = booths_val['partId']
            o_partNumber = booths_val['partNumber']
            o_partName = booths_val['partName']

            with open("ConstituencyWiseBoothsDetails.csv", "a", newline="") as csvfile:
                csv_writer = csv.writer(csvfile)
                csv_writer.writerow([o_state, o_districtNo, o_districtValue, o_districtCd, o_asmblyNo, o_asmblyName, o_partId, o_partNumber, o_partName])




