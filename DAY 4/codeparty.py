day = input()
attendees = int(input())

weekdays = ["MON", "TUE", "WED", "THU"]
weekends = ["FRI", "SAT", "SUN"]

if attendees < 0 or (day not in weekdays and day not in weekends):
    print("Invalid Input")

elif day in weekdays:
    if 700 <= attendees <= 1000:
                  print("Successful")
    else:
        print("UnSuccessful")

else:
    if attendees >= 1500:
        print("Successful")
    else:
        print("UnSuccessful")