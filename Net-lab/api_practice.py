import json

api_response = '''
{
    "switches": [
        {
            "hostname": "SW1",
            "ip": "10.10.10.1",
            "status": "up"
        },
        {
            "hostname": "SW2",
            "ip": "10.10.10.2",
            "status": "down"
        },
        {
            "hostname": "SW3",
            "ip": "10.10.10.3",
            "status": "up"
        }
    ]
}
'''

data = json.loads(api_response)

for switch in data["switches"]:
    if switch["status"] == "up":
        print(switch["hostname"], "-", switch["ip"], "- Operational")
    else:
        print(switch["hostname"], "-", switch["ip"], "- Needs attention")
