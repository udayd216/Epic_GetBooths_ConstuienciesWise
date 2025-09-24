import requests

url = "https://gateway-voters.eci.gov.in/api/v1/common/constituencies?stateCode=S01"



payload = {}
headers = {
  'Cookie': 'cookiesession1=678B287E1365041DED830067BA3003AF'
}

response = requests.request("GET", url, headers=headers, data=payload)

print(response.text)