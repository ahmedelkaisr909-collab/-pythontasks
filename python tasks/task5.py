import numpy as np
import string

N, M = map(int, input("enter the rows and columns in order: ").split())  # Read number of rows and columns

matrix = np.array([list(input(f"enter the elements with no spaces of the row {i+1}: ")) for i in range(N)])  # Input matrix rows as lists and convert to numpy array

read_text = ''.join(matrix[row, col] for col in range(M) for row in range(N))  # Read matrix column-wise and join characters

allowed = string.ascii_letters + string.digits 
is_allowed = np.array([c in allowed for c in read_text])  

length = len(read_text)

prev_allowed = np.concatenate(([False], is_allowed[:-1]))  
next_allowed = np.concatenate((is_allowed[1:], [False]))  

add_space = (~is_allowed) & prev_allowed & next_allowed  # True where current char is non-alphanumeric but surrounded by alphanumerics

result_chars = np.array(list(read_text))  # Convert text to numpy char array

result_chars = np.where(is_allowed, result_chars, ' ')  # Replace non-alphanumerics with space
result_chars = np.where(add_space, ' ', result_chars)  # Keep spaces only where between alphanumerics

decoded = ''.join(result_chars)  

while "  " in decoded:  
    decoded = decoded.replace("  ", " ")

print(decoded.strip())  


