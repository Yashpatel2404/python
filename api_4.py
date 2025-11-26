import requests
import json
import pandas as pd
class a:
    def __init__(self,api_key):
        self.url = 'https://api.api-ninjas.com/v1/randomuser'
        self.headers={'X-Api-Key': 'KU6Izs0VUa0IfL7Pjn3h4A==SH9fezHVPnq0lyz8'}
    
    def response(self,response):    
        response = requests.get(self.url, headers=self.headers)
        if response.status_code == requests.codes.ok:
            print(response.text)
        else:
            print("Error:", response.status_code, response.text)
            response.text

    
    _val = json.loads(response.text)
