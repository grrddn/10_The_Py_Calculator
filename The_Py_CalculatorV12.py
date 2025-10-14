print("""

WELCOME TO THE PY CALCULATOR
            V.1.2

""")

def add(n1, n2):
  return n1 + n2

def subtract(n1, n2):
  return n1 - n2

def multiply(n1, n2):
  return n1 * n2

def divide(n1, n2):
  return n1 / n2

operations = {
  "+": add,
  "-": subtract,
  "*": multiply,
  "/": divide,
}


n1 = int(input("What's the first number? \n: "))
continue_operation = 'y'

while continue_operation == 'y':
  for i in operations:
    print(i)
  operator = input("Pick an operator from the line above: \n")
  n2 = int(input("What's the second number? \n: "))
  resultado = operations[operator](n1, n2)
  print(f"{n1} {operator} {n2} = {resultado}")
  continue_operation = input(f"Type 'y' to continue calculating with {resultado}, or type 'n' to start a new calculation: \n")
  if continue_operation == "y":
    n1 = resultado
  else:
    continue_operation = 'n'
    print(f"Result: {resultado}")


