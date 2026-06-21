#===============
#MY WEATHER REPORT
#===============

city = input("Enter ur city name:")
temp = float(input("Enter todays temperature in C:"))

if temp > 35:
    print("Warning: HOT TODAY")

if temp > 25:
    print("Great day :)")
else:
    print("getta jacket")

if temp > 35:
        print("Weather: SCORCH UR HEAD WITH JALPENO")
elif temp > 25:
        print("Weather: Warm or sunny")
elif temp > 15:
        print("Weather: SOMEONES GONNA SNOW")
else:
        print("Weather: COld - its raining sowvalls")

import datetime
import calendar

now = datetime.datetime.now()
print("City:", city)
print("Time now:", now)

print(calendar.calendar(now.year))