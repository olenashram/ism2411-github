# app.py
# Simple program to calcuate weekly study hours based on user input

# Greetings
print("Welcome to my Python program!")

# Ask user for daily study time as text
hours = input("How many hours did you study today? ")

# Convert the input into a number using basic error handling
try:
    hours = float(hours) # Convert text to float
except ValueError:
    # Runs if user types in something that isn't a number
    print("Please enter a valid number.")
    exit()

# Calculate weekly study hours (simple)
weekly_hours = hours * 7

# Display results to user
print(f"If you study {hours} hours a day, you will study {weekly_hours} hours a week.")