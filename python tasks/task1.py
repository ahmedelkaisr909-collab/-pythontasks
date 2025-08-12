print ("welcome to my chatbot")  # Greet the user

myname = input ("what is your name ")  # Ask for user's name
n= int(input(" how many numbers you want to enter "))  # Ask how many numbers user wants to input

response={"hello": "hi there",
          "how are you":"fine thanky you",
          "your name": "my name is chatbot "
          }  # Predefined responses for some text inputs

numbers =[]  # Initialize empty list to store numbers

for i in range(n):  # Loop to get all numbers from user
    num= int (input("enter nuumber "))
    numbers.append(num)  # Add each number to the list

operation = input ("enter the oprration you want to do   ")  # Ask user what operation to perform

if operation =="sum" or operation=="addition":
    print ("the sum of the numbers =", sum(numbers))  # Calculate and print sum

elif operation ==  "subtraction":
    result1=numbers[0]
    for i in range(1,len(numbers)):
        result1= result1- numbers[i]  # Subtract all numbers from the first
    print ("the result of the subtraction is =" ,result1)

elif operation=="multiplication":
    result2=1
    for j in range (len (numbers)):
        result2=result2*numbers[j]  # Multiply all numbers
    print ("the result of  multiplication =" ,result2)

elif operation=="division":
    for k in range (len(numbers)):
        for L in range (k+1,len(numbers)):
            try:
                result3=numbers[k]/numbers[L]  # Divide pairs of numbers
                print ("the res ault of divison is = "  ,result3)
            except ZeroDivisionError:
                    print("Error:division by zero is not allowed")  # Handle division by zero error

else:
    if operation in response:
        print(response[operation])  # Respond with predefined answer if available
    else:
        print("invalid operation for now choose sum ,subtraction , multiplication or division")
        learn= input("do you want to teach me a new operation ? (yes/no)")
        if learn=="yes":
            newoperation = input("what is the new operation")
            newresponse=int(input("what is the answer of the operaton"))
            response[newoperation] = newresponse  # Learn new operation and answer
            print(f"thanks{myname} for teaching me {newoperation} operation with answer {newresponse}")
        else:
            print("OK we will do it later")

print (" thanks for using my chatbot, ",myname  )  # Thank user at the end