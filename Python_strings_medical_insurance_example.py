medical_data = \
"""Marina Allison   ,27   ,   31.1 , 
#7010.0   ;Markus Valdez   ,   30, 
22.4,   #4050.0 ;Connie Ballard ,43 
,   25.3 , #12060.0 ;Darnell Weber   
,   35   , 20.6   , #7500.0;
Sylvie Charles   ,22, 22.1 
,#3022.0   ;   Vinay Padilla,24,   
26.9 ,#4620.0 ;Meredith Santiago, 51   , 
29.3 ,#16330.0;   Andre Mccarty, 
19,22.7 , #2900.0 ; 
Lorena Hodson ,65, 33.1 , #19370.0; 
Isaac Vu ,34, 24.8,   #7045.0"""

# Add your code here
updated_medical_data = medical_data.replace('#', '$')
print(updated_medical_data)
# The replace() method replaces a '#' with '$'.

num_records = 0
for record in updated_medical_data:
    if record == '$':
        num_records += 1
print("There are " + str(num_records) + " medical records in the data.")

medical_data_split = updated_medical_data.split(';')
medical_records = []
for data in medical_data_split:
    medical_records.append(data.split(','))
# The split() method splits a string into a list where each word is a list item.
print(medical_records)

medical_records_clean = []
for record in medical_records:
    record_clean = []
    for item in record:
        record_clean.append(item.strip())
    medical_records_clean.append(record_clean)
print(medical_records_clean)

names = []
for record in medical_records_clean:
    names.append(record[0].upper())

ages = []
bmis = []
insurance_costs = []

for record in medical_records_clean:
    ages.append(record[1])
    bmis.append(record[2])
    insurance_costs.append(record[3])

print(names)
print(ages)
print(bmis)
print(insurance_costs)
total_bmi = 0

for bmi in bmis:
    total_bmi += float(bmi)
average_bmi = total_bmi / len(bmis)

insurance_costs_clean = [insurance.split('$') for insurance in insurance_costs]
insurance_cost_average = 0
for cost in insurance_costs_clean:
    insurance_cost_average += float(cost[1])
insurance_cost_average = insurance_cost_average / len(insurance_costs_clean)

for index in range(len(names)):
    print(
        names[index], "is", int(ages[index]), "years old with a BMI of", float(bmis[index]), "and an insurance cost of $", float(insurance_costs_clean[index][1])
    )
  