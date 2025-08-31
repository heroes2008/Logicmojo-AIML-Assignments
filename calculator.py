
# Online Python - IDE, Editor, Compiler, Interpreter

opeartion = input("Please enter a operation => add / subtract / multiply / divide:")
num1 = int(input("Please enter first number:"))
num2 = int(input("Please enter second number:"))
#result = 0

def calculate(opeartion, num1, num2):
    if(opeartion == "add"):
        result = num1 + num2
    elif(opeartion == "subtract"):
        result = num1 - num2
    elif(opeartion == "multiply"):
        result = num1 * num2
    elif(opeartion == "divide"):
        result = num1 / num2
    return result
    
result = calculate(opeartion, num1, num2)
        
#print(f'Sum of {a} and {b} is {sum(a, b)}')
print(f'Result is {result}')
