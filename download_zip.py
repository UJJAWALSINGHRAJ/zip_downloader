import requests

url = "https://transtats.bts.gov/PREZIP/On_Time_Reporting_Carrier_On_Time_Performance_1987_present_2010_1.zip"

r = requests.get(url)

file = open("dataset.zip", "wb")
file.write(r.content)
file.close()

print("Download Complete")