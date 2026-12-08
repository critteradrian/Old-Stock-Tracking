import requests
from twilio.rest import Client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

account_sid = #
auth_token = #

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

API_KEY = #
NEWS_API_KEY = #

parameters = {
    "function": "TIME_SERIES_DAILY",
    "symbol": f"{STOCK_NAME}",
    "apikey": f"{API_KEY}"
}

# Yesterday's closing price
connection = requests.get(STOCK_ENDPOINT, params=parameters)
connection.raise_for_status()
data = connection.json()
ts_dict = data["Time Series (Daily)"]
data_list = [value for (key, value) in ts_dict.items()]
yesterday_info = data_list[0]
yesterday_closing = float(yesterday_info["4. close"])

# Day before yesterday's closing price
day_before_yesterday_info = data_list[1]
day_before_yesterday_closing = float(day_before_yesterday_info["4. close"])

difference = abs(yesterday_closing - day_before_yesterday_closing)

percent_format = int((difference/yesterday_closing*100))
symbol = ""
if percent_format > -1:
    symbol = "🔺"
else:
    symbol = "🔻"
the_percentage = f"{percent_format}% {symbol}"
print(the_percentage)

# Get news???
if percent_format > -1:
    news_parameters = {
        "apiKey": NEWS_API_KEY,
        "qInTitle": COMPANY_NAME,
    }

    connection2 = requests.get(NEWS_ENDPOINT, params=news_parameters)
    connection2.raise_for_status()
    news_data = connection2.json()

    first_3_articles = news_data["articles"][:3]


    headlines = [value["title"] for value in first_3_articles]
    descriptions = [value["description"] for value in first_3_articles]
    print(headlines)
    print(descriptions)

    client = Client(account_sid, auth_token)
    value = 0
    for headline in headlines:
        message = client.messages \
            .create(
            body=f"{STOCK_NAME}: {the_percentage}\nHeadline: {headlines[value]}\nBrief: {descriptions[value]}",
            from_=#,
            to=#
        )
        value += 1\
