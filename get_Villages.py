import requests
import json

# Villages
url = "https://gateway-voters.eci.gov.in/api/v1/printing-publish/get-part-list"

payload = json.dumps({
  "stateCd": "S01",
  "districtCd": "S0118",
  "acNumber": 117
})
headers = {
  'Content-Type': 'application/json',
  'Cookie': 'cookiesession1=678B287E1365041DED830067BA3003AF'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)