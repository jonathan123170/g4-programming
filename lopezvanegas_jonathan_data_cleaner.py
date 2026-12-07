"""
Filename: data_cleaner.py
Author: <Lopez Vanegas, Jonathan>
Created: <12/7/26>
Instructor: <Mr. Burgess>
"""

raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]
bool_data = []
num_data = []
str_data = []
for element in range(len(raw_data)):
    if type(raw_data[element]) == bool:
        bool_data.append(raw_data[element])
    if type(raw_data[element]) == int:
            num_data.append(float(raw_data[element]))
    if type(raw_data[element]) == float:
        num_data.append(raw_data[element])
    if type(raw_data[element]) == str:
        str_data.append(raw_data[element])
print("Numbers:")
print(num_data)
print("\nStrings:")
print(str_data)
print("\nBooleans:")
print(bool_data)