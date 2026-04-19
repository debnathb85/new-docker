from rich.console import Console
from rich.text import Text
console = Console()
# Function to calculate the sum
def calculate_sum(num1, num2):
    return num1 + num2

# Intake two numbers from the user
# float() is used to allow for decimal numbers; use int() for whole numbers only
try:
    number1 = float(input("Enter the first number: "))
    number2 = float(input("Enter the second number: "))

    # Call the function and store the result
    result = calculate_sum(number1, number2)

    # Display the result
    styled_text = Text(f"The sum of {int(number1)} and {int(number2)} is {int(result)}", style="bold green on black")
    console.print(styled_text)
except ValueError:
    console.print(Text("Error: Please enter valid numeric values.", style="bold red on black"))