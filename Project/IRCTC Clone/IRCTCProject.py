# ? IRCTC Mini Project

# Step1 Import the required libraries
import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("IRCTC_API_KEY")


class IRCTC:
    def __init__(self):
        user_input = input("""
                           How would you like to proceed?

                           1. Enter 1 to check live train status
                           2. Enter 2 to check PNR
                           3. Enter 3 to check Train Schedule

                           """)

        if user_input == "1":
            print("Live Train Status")

        elif user_input == "2":
            print("PNR")
        else:
            self.train_Scheduled()

    def train_Scheduled(self):
        train_number = input("Enter the Train Number: ")

        self.fetch_details(train_number)

    def fetch_details(self, trainNumber):
        data = requests.get(
            f"https://api.indianrailapi.com/api/v2/TrainSchedule/apikey/{api_key}/TrainNumber/{trainNumber}"
        )

        data = data.json()

        print(f"The train {data['trainName']} will go through the following stations: ")

        for i in data["route"]:
            print(
                f"{i['stationName']} | {i['arrivalTime']} | {i['departureTime']} | {i['distance']} "
            )


obj = IRCTC()
