# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print_greeting()

#exercise 1 
#checking vowel or consonant
def check_letter():
    letter= input("Enter a letter: ")

    #checking if the user typed exactly one letter
    if not letter.isalpha():
        print("Please print a valid letter.")
        return

    #we onvert to lowercase to make the checking easier
    letter = letter.lower()

    if letter in "aeiou":
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")
    
check_letter()

# exercise 2 checking to see if old enough to vote
def check_voting_eligibility():
    age_input = input("Please enter your age: ")

    #to try converting to a number 
    try:
        age = int(age_input)
    except ValueError:
        print("Please enter a valid number. ")
        return

    #to make sure negative numbers are not valid to be ages
    if age < 0:
        print("Age cannot be negative. ")
        return
    
    voting_age = 18 
    #is the minimum

    if age >= voting_age:
        print(f"You are {age} years old. Ypu are eligible to vote ")
    else:
        print(f"You are {age} years old.You are not old enpugh to vote yet ")

check_voting_eligibility()

#exercise 3
def calculate_dog_years():
    age_input = input("Input a dog's age: ")

    # try to convert to a number
    try:
        age = int(age_input)
    except ValueError:
        print("Please enter a valid number.")
        return

    if age < 0:
        print("Age cannot be negative.")
        return

    # Calculate dog years
    if age <= 2:
        dog_years = age * 10
    else:
        dog_years = 20 + (age - 2) * 7

    print(f"The dog's age in dog years is {dog_years}.")

calculate_dog_years()

#exercise 4
def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    raining = input("Is it raining? (yes/no): ").lower()

    # if it is Cold AND raining
    if cold == "yes" and raining == "yes":
        print("Wear a waterproof coat.")

    # if it is Cold BUT not raining
    elif cold == "yes" and raining == "no":
        print("Wear a warm coat.")

    # if it is Not cold BUT raining
    elif cold == "no" and raining == "yes":
        print("Carry an umbrella.")

    # if it is Not cold AND not raining
    else:
        print("Wear light clothing.")

weather_advice()

#exercise 5 
def determine_season():
    # Asking for the month and day
    month = input("Enter the month of the year (Jan - Dec): ").title()
    day_input = input("Enter the day of the month: ")

    # converting the day to a number
    try:
        day = int(day_input)
    except ValueError:
        print("Please enter a valid day number.")
        return

    # Months grouped by season transitions
    winter_months = ("Dec", "Jan", "Feb", "Mar")
    spring_months = ("Mar", "Apr", "May", "Jun")
    summer_months = ("Jun", "Jul", "Aug", "Sep")
    fall_months   = ("Sep", "Oct", "Nov", "Dec")

    season = ""

    # Determinining the season
    if month in winter_months:
        season = "Winter"
        if month == "Mar" and day >= 20:
            season = "Spring"
        if month == "Dec" and day < 21:
            season = "Fall"

    elif month in spring_months:
        season = "Spring"
        if month == "Jun" and day >= 21:
            season = "Summer"
        if month == "Mar" and day < 20:
            season = "Winter"

    elif month in summer_months:
        season = "Summer"
        if month == "Sep" and day >= 22:
            season = "Fall"
        if month == "Jun" and day < 21:
            season = "Spring"

    elif month in fall_months:
        season = "Fall"
        if month == "Dec" and day >= 21:
            season = "Winter"
        if month == "Sep" and day < 22:
            season = "Summer"

    else:
        print("Please enter a valid month (e.g., Jan, Feb, Mar).")
        return

    print(f"{month} {day} is in {season}.")

determine_season()
