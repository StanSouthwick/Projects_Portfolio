medical_costs = {"Marina": 6607.0, "Vinay": 3225.0}
medical_costs.update({"Connie": 8886.0, "Isaac": 16444.0, "Valentina": 6420.0}) # Update multiple entries to dictionary
medical_costs["Vinay"] = 3325.0
print(medical_costs)

total_cost = 0
# Calculate the total cost of insurance and then turn into the average cost
for cost in medical_costs.values():
    total_cost += cost

average_cost = total_cost / len(medical_costs)
print("Average Insurance Cost: \n" + str(average_cost))

#Combining two lists into a dictionary then using comprehension to create a new dictionary
names = ["Marina", "Vinay", "Connie", "Isaac", "Valentina"]
ages = [27, 24, 43, 35, 52]
zipped_ages = list(zip(names, ages))
names_to_ages = {name: age for name, age in zipped_ages}
print(names_to_ages)

marina_age = names_to_ages.get("Marina", 0)
print(f"Marina's age is {marina_age}")

# Creating a nested dictionary to store more detailed medical records
medical_records = {}
medical_records["Marina"] = {"Age": 27, "Sex": "Female", "BMI": 31.1, "Children": 2, "Smoker": "Non-smoker", "Insurance_cost": 6607.0}
medical_records["Vinay"] = {"Age": 24, "Sex": "Male", "BMI": 26.9, "Children": 0, "Smoker": "Non-smoker", "Insurance_cost": 3225.0}
medical_records["Connie"] = {"Age": 43, "Sex": "Female", "BMI": 25.3, "Children": 3, "Smoker": "Non-smoker", "Insurance_cost": 8886.0}
medical_records["Isaac"] = {"Age": 35, "Sex": "Male", "BMI": 20.6, "Children": 4, "Smoker": "Smoker", "Insurance_cost": 16444.0}
medical_records["Valentina"] = {"Age": 52, "Sex": "Female", "BMI": 18.7, "Children": 1, "Smoker": "Non-smoker", "Insurance_cost": 6420.0}

# Accessing Connie's insurance cost
Connies_insurance_cost = medical_records["Connie"]["Insurance_cost"]
print(f"Connie's insurance cost is {Connies_insurance_cost} dollars.")

medical_records.pop("Vinay", None)

# Looping through the dictionary to print each person's medical record
for name, record in medical_records.items():
    age = record["Age"]
    sex = record["Sex"]
    bmi = record["BMI"]
    children = record["Children"]
    smoker = record["Smoker"]
    insurance_cost = record["Insurance_cost"]
    print(f"{name} is a {age} year old {sex} {smoker} with a BMI of {bmi} and an insurance cost of {insurance_cost} dollars.")

# Function to update or add a new medical record
    def update_medical_records(name, age, sex, bmi, children, smoker, insurance_cost):
        medical_records[name] = {
            "Age": age,
            "Sex": sex,
            "BMI": bmi,
            "Children": children,
            "Smoker": smoker,
            "Insurance_cost": insurance_cost
        }

# Function to create a monthly outgoings dictionary - random having fun with it
    def monthly_outgoings(month, rent, utilities, groceries, car, subscriptions, other):
        Monthly_outgoings = {}
        Monthly_outgoings[month] = {
            "Month": month,
            "Rent": rent,
            "Utilities": utilities,
            "Groceries": groceries,
            "Car": car,
            "Subscriptions": subscriptions,
            "Other": other
        }
