# Initialize a list called data_entries with ten string values 
data_entries = [
    "DANIEL", "DARLINGTON", "RAPHAEL", "GODFREY", "IHECHI", "SAMUEL", "EDDIE", "MAZO", "SOMTO", "FAITH"
]

# Extract the first three elements
first_three = data_entries[:3]

# Extract the last three elements 
last_three = data_entries[-3:]

# Extract the middle 4 elements (Positions 3 to 6)
middle_four = data_entries[3:7]

# Create a string and reverse it using slicing 
sample_string = "DataEngineering"
reversed_string = sample_string[::-1]

# Sample every 3rd element from the list
every_third = data_entries[::3]

# Get a number from the user as a string
user_input = input("Enter a number: ")

# Convert to integer and multiply by 2
result = int(user_input) * 2

# Add the result as a new entry to the list 
data_entries.append(str(result))

# Print results

print("\nFirst three elements:", first_three)
print("Last three elements:", last_three)
print("Middle of elements:", middle_four)
print("Reversed string:", reversed_string)
print("Every 3rd element:", every_third)
print("Calculation result:", result)
print("Updated data_entries list:", data_entries)