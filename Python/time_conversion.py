def timeConversion(s):
    hour = int(s[0:2])
    remaining = s[2:8]
    period = s[8:10]

    if period == "AM" and hour == 12:
        hour = 0

    elif period == "PM" and hour != 12:
        hour = hour + 12

    return f"{hour:02d}{remaining}"


s = input()
print(timeConversion(s))
