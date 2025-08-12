def generatemaximum(lists, index, current, M):
    global max_S
    if index == len(lists):
        # Calculate sum of squares of current combination modulo M
        total = sum(x**2 for x in current) % M
        # Update max_S if current total is greater
        if total > max_S:
            max_S = total
        return
    
    # Loop through elements of current list at 'index'
    for num in lists[index]:
        current.append(num)  # Choose current element
        generatemaximum(lists, index+1, current, M)  # Recursive call for next list
        current.pop()  # Backtrack to try next element


parts= input("enterhow many lists you want and the modeuler").split()
k=int(parts[0])  # Number of lists
if k < 1 or k > 7:
    print("invalid input")
    exit()

m=int(parts[1])  # Modulo value
if m<1 or m>1000:
     print("invalid input")
     quit()

lists=[]

for i in range(k):
    print(f"Enter the number of elements in list{i+1}, followed by the elements separated by spaces:")
    parts = input().split()
    Ni=int(parts[0])  # Number of elements in current list
    if Ni<1 or Ni>7:
        print("invalid input")
        exit()
    elements=[int (x) for x in parts [1:]]  # List elements
    for element in elements:
        if element<1 or element>10**9:
           print("invalid input")
           exit()
    lists.append(elements)  # Add list to main lists
    
max_S=0  # Initialize maximum sum modulo
generatemaximum(lists,0,[],m)  # Start recursive search
print (max_S)  # Print maximum found value
