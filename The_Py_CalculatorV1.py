print("""

WELCOME TO THE PY CALCULATOR
            V.1

""")

def calculator():
  continue_operation = 'y'
  first_num = float(input("What's the first number? \n: "))

  while continue_operation == 'y':
    operator = input("Pick an operator from the line above: \n+ \n- \n* \n / \n")
    second_num = float(input("What's the second number? \n: "))

    if operator == "+":
      resultado = first_num + second_num
    elif operator == "-":
      resultado = first_num - second_num
    elif operator == "*":
      resultado =  first_num * second_num
    elif operator == "/":
      if second_num == 0:
        print("You can't divide by zero")
        continue
      else:
        resultado =  first_num / second_num
    else:
      print("Invalid operator")
      continue

    continue_operation = input(f"Type 'y' to continue calculating with {resultado}, or type 'n' to start a new calculation: \n")

    if continue_operation == "y":
      first_num = resultado
    else:
      continue_operation = 'n'
      print(f"Result: {resultado}")

calculator()