import math
from datetime import datetime, timedelta

def calculate_days_since_birthday(birth_date, current_date):
    # Calculate the difference in days between current date and birth date
    delta = current_date - birth_date
    return delta.days

def calculate_biorhythms(days_since_birthday):
    physical = math.sin((2 * math.pi / 23) * days_since_birthday)
    emotional = math.sin((2 * math.pi / 28) * days_since_birthday)
    intellectual = math.sin((2 * math.pi / 33) * days_since_birthday)
    return physical, emotional, intellectual

def main():
    # Get user's birth year, month, and day
    birth_year = int(input("Enter your birth year: "))
    birth_month = int(input("Enter your birth month (1-12): "))
    birth_day = int(input("Enter your birth day (1-31): "))

    # Get current date
    current_date = datetime.now()

    # Create a datetime object for the birth date
    birth_date = datetime(birth_year, birth_month, birth_day)

    # Calculate days since last birthday
    days_since_birthday = calculate_days_since_birthday(birth_date, current_date)

    print("Days since your last birthday:", days_since_birthday)

    # Calculate biorhythms
    physical, emotional, intellectual = calculate_biorhythms(days_since_birthday)

    print("Physical biorhythm:", physical)
    if physical > 0.5:
        print("Congratulations! You're in a good physical condition.")
    elif physical < -0.5:
        print("Take care! Your physical condition needs attention.")
        # Check the next day's physical biorhythm
        next_day_physical = calculate_biorhythms(days_since_birthday + 1)[0]
        if next_day_physical > physical:
            print("Tomorrow's physical condition is better.")
        else:
            print("Tomorrow's physical condition is not better.")

    print("Emotional biorhythm:", emotional)
    if emotional > 0.5:
        print("Congratulations! You're in a good emotional state.")
    elif emotional < -0.5:
        print("Take care! Your emotional state needs attention.")
        # Check the next day's emotional biorhythm
        next_day_emotional = calculate_biorhythms(days_since_birthday + 1)[1]
        if next_day_emotional > emotional:
            print("Tomorrow's emotional state is better.")
        else:
            print("Tomorrow's emotional state is not better.")

    print("Intellectual biorhythm:", intellectual)
    if intellectual > 0.5:
        print("Congratulations! You're in a good intellectual phase.")
    elif intellectual < -0.5:
        print("Take care! Your intellectual phase needs attention.")
        # Check the next day's intellectual biorhythm
        next_day_intellectual = calculate_biorhythms(days_since_birthday + 1)[2]
        if next_day_intellectual > intellectual:
            print("Tomorrow's intellectual phase is better.")
        else:
            print("Tomorrow's intellectual phase is not better.")

if __name__ == "__main__":
    main()

# 15 minut