import requests
import matplotlib.pyplot as plt
import time

# 🔑 YOUR THINGSPEAK DETAILS
CHANNEL_ID = "3353136"
READ_API_KEY = "SFYL5RMZ4Q6KWNB6"

URL = f"https://api.thingspeak.com/channels/{3353136}/feeds.json?api_key={"SFYL5RMZ4Q6KWNB6"}&results=10"

while True:
    response = requests.get(URL)
    data = response.json()

    feeds = data['feeds']

    temps = []
    times = []

    for feed in feeds:
        temps.append(float(feed['field1']))
        times.append(feed['created_at'])

    plt.clf()
    plt.plot(temps, marker='o')
    plt.title("Live IoT Temperature Dashboard")
    plt.xlabel("Time")
    plt.ylabel("Temperature")
    plt.xticks(rotation=45)

    plt.pause(2)
    time.sleep(5)