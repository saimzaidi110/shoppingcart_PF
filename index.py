#  BMI CALCULATOR
def calculate_bmi(weight, height):
    return round(weight / (height ** 2), 2)

#  WATER INTAKE SUGGESTION
def water_intake(weight):
    return round(weight * 0.033, 1)

# WELCOME MESSAGE
def welcome_user(name):
    return f"Welcome to Gym, {name}!"


# -----------------------------

name = input("Enter your name: ")
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (meters): "))


print("\n--- RESULT ---")
print(welcome_user(name))
print("Your BMI is:", calculate_bmi(weight, height))
print("Suggested water intake (liters):", water_intake(weight))
