rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of cols: "))

matrix = []

for row in range(rows):
    list1 = input(f"Enter {cols} digits separated by comma: ")
    final_list = list1.split(",")
    matrix.append(final_list)

print(matrix)
position = input("select position to insert emojis:")
#32
row_position = int(position[0])
col_position = int(position[1])
new_row = matrix[row_position-1]
new_row[col_position-1] = '😀'
print(matrix)


