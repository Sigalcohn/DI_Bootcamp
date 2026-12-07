#Solve the Matrix



MATRIX_STR = '''
7ir
Tsi
h%x
i ?
sM# 
$a 
#t%'''

# Step 1: Convert the string into a 2D list
matrix = []

for row in MATRIX_STR.strip().splitlines():
    matrix.append(list(row))

# Step 2: Read the matrix column by column
rows = len(matrix)
columns = len(matrix[0])

message = ""

for column in range(columns):
    for row in range(rows):
        message += matrix[row][column]

# Steps 3 and 4: Filter letters and replace symbols
decoded_message = ""
space_needed = False

for char in message:
    if char.isalpha():
        if space_needed and decoded_message:
            decoded_message += " "

        decoded_message += char
        space_needed = False

    else:
        space_needed = True

# Step 5: Print the secret message
print(decoded_message)
