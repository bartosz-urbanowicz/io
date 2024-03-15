from datetime import date
import math

birth_year = int(input("birth year: "))
birth_month = int(input("birth month: "))
birth_day = int(input("birth day: "))

birth_date = date(birth_year, birth_month, birth_day)
curr_date = date.today()
delta = (curr_date - birth_date).days
print("days since your birthday:", delta)

def wave(delta, x):
    return math.sin(((2 * math.pi) / x) * delta)

physical = wave(delta, 23)
emotional = wave(delta, 28)
intelectual = wave(delta, 33)
waves = {"physical": physical, "emotional": emotional, "intelectual": intelectual}

for key, value in waves.items():
    print(key + ":", value)
    if (value > 0.5):
        print("this is good :)")
    elif (value < -0.5):
        print("this is bad :(")
        match key:
            case "physical":
                new_value = wave(delta + 1, 23)
            case "emotional":
                new_value = wave(delta + 1, 28)
            case "intelectual":
                new_value = wave(delta + 1, 33)
        if (new_value > value):
            print("tomorrow will be better!")
    else:
        print("this is average")

# 40 minut