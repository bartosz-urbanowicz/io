from datetime import date
import math

def calculate_days_since_birth(birth_year, birth_month, birth_day):
    birth_date = date(birth_year, birth_month, birth_day)
    curr_date = date.today()
    return (curr_date - birth_date).days

def wave(delta, x):
    return math.sin((2 * math.pi / x) * delta)

def check_quality(value):
    if value > 0.5:
        return "this is good :)"
    elif value < -0.5:
        return "this is bad :("
    else:
        return "this is average"

def predict_tomorrow(delta, wave_type, value):
    if wave_type == "physical":
        new_value = wave(delta + 1, 23)
    elif wave_type == "emotional":
        new_value = wave(delta + 1, 28)
    elif wave_type == "intellectual":
        new_value = wave(delta + 1, 33)
    else:
        return "Unknown wave type"
    
    if new_value > value:
        return "tomorrow will be better!"
    else:
        return "tomorrow will be similar or worse."

def main():
    birth_year = int(input("Enter birth year: "))
    birth_month = int(input("Enter birth month: "))
    birth_day = int(input("Enter birth day: "))
    
    delta = calculate_days_since_birth(birth_year, birth_month, birth_day)
    print("Days since your birthday:", delta)

    waves = {"physical": wave(delta, 23),
             "emotional": wave(delta, 28),
             "intellectual": wave(delta, 33)}

    for key, value in waves.items():
        print(key + ":", value)
        print(check_quality(value))
        
        if abs(value) > 0.5:
            print(predict_tomorrow(delta, key, value))

if __name__ == "__main__":
    main()