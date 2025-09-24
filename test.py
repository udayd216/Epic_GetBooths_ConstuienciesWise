import requests
import json

url = "https://gateway-voters.eci.gov.in/api/v1/common/constituencies?stateCode=S01"

payload = {}
headers = {
  'Cookie': 'cookiesession1=678B287E1365041DED830067BA3003AF'
}

json_dist_array  = requests.request("GET", url, headers=headers, data=payload)
dist_data = json_dist_array.json()

dist_list = []

for item in dist_data:
    dist_details = {"asmblyNo":None, "stateCd":None,"districtCd":None, "asmblyName":None}

    dist_details['asmblyNo'] = item['asmblyNo']
    dist_details['stateCd'] = item['stateCd']
    dist_details['districtCd'] = item['districtCd']
    dist_details['asmblyName'] = item['asmblyName']

    dist_list.append(dist_details)

print(dist_list)