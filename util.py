import requests
import json
import os
from dotenv import load_dotenv, dotenv_values

load_dotenv()
DOMAIN = os.getenv("DOMAIN")
API_KEY = os.getenv("API_KEY")

def getStockValueByDate(stock, date):
    # symbol = searchTicker(stock)
    function="TIME_SERIES_DAILY"
    url = DOMAIN +"function="+ function + "&symbol=" + stock + "&apikey=" + API_KEY
    request = requests.get(url)
    data = request.json()
    return json.dumps(data["Time Series (Daily)"][date])

def getStockLatestValue(stock):
    function="GLOBAL_QUOTE"
    url = DOMAIN +"function="+ function + "&symbol=" + stock + "&apikey=" + API_KEY
    request = requests.get(url)
    # print(type(request))
    data = request.json()
    return json.dumps(data["Global Quote"])

# nema nacin da se formatiraat podatocite za ubavo da bidat prikazani na ekran
def getTopGainersAndLosers():
    function="TOP_GAINERS_LOSERS"
    url = DOMAIN +"function="+ function + "&apikey="+API_KEY
    request = requests.get(url)
    data = request.json()
    return json.dumps(data)

def getSMA(stock, date):
    function="SMA"
    url = DOMAIN +"function="+ function + "&symbol=" + stock + "&interval=monthly&time_period=10&series_type=open" + "&apikey="+API_KEY
    request = requests.get(url)
    data = request.json()
    return json.dumps(data["Technical Analysis: SMA"][date])

def getMarketStatus():
    function="MARKET_STATUS"
    url = DOMAIN + "function="+function+"&apikey="+API_KEY
    request = requests.get(url)
    data = request.json()
    return json.dumps(data["markets"][0])

def searchTicker(stock):
    function="SYMBOL_SEARCH"
    url = DOMAIN + "function="+function+"&keywords="+stock+"&apikey="+API_KEY
    request = requests.get(url)
    data = request.json()
    return json.dumps(data["bestMatches"][1]["1. symbol"])
