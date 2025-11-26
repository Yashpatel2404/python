import requests
import pandas as pd

class RandomUserFetcher:
    def __init__(self, api_key):
        self.url = "https://api.api-ninjas.com/v1/randomuser"
        self.headers = {"X-Api-Key": api_key}

    
    def get_user(self):
        response = requests.get(self.url, headers=self.headers)
        if response.status_code == 200:
            return response.json()
        else:
            print("Error:", response.status_code, response.text)
            return None

    
    def get_multiple_users(self, count=20):
        users = []
        for _ in range(count):
            data = self.get_user()
            if data:
                users.append(data)
        return users


    def to_dataframe(self, users):
        return pd.DataFrame(users)

    
    def save_to_excel(self, df, filename="users.xlsx"):
        df.to_excel(filename, index=False)
        print(f"Data saved to {filename}")

def main():
    api_key = {'KU6Izs0VUa0IfL7Pjn3h4A==SH9fezHVPnq0lyz8'}   
    fetcher = RandomUserFetcher(api_key)

    users = fetcher.get_multiple_users(20)
    df = fetcher.to_dataframe(users)
    print(df.head())  

    fetcher.save_to_excel(df)

if __name__ == "__main__":
    main()