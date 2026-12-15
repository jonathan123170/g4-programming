"""
Filename: <3x3_grid_calculator.py>
Author: <Lopez Vanegas, Jonathan>
Created: <12/11/26>
Instructor: <Mr. Burgess>
"""

number_line = [[1,2,3],
               [4,5,6],
               [7,8,9]]

print("Grid:\n")
for element in range(len(number_line[0])):\
    print(number_line[element][0],
          number_line[element][1],
          number_line[element][2])
for number in range(len(number_line)):
    number_line[number][0] = number_line[number][0] + number_line[number][1] + number_line[number][2]
print(f"Sum:{number_line[0][0]+number_line[1][0]+number_line[2][0]}")