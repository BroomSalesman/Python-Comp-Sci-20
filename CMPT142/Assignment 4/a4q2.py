from numpy import linalg


def get_file():
    """Collects the file name from the user and checks if the file path is valid."""

    while True:
        filename =input("Enter equation system file name for solving (e.g. C:/Folder1/Folder2/Folder3/file.txt):\n")
        try:
            file = open(filename, "r")
            file.close()
            break

        #Keep asking for input until a valid file path is entered
        except FileNotFoundError:
            print("File not found. Try again. ")

    return filename

def get_equations(file_name):
    """Extracts the expressions and constants from a text file with system of equations.

        Parameters:
            file_name (str): The name or path of the text file containing the equations.

        Returns:
            tuple: A tuple consisting of two lists, a list of strings
            containing the left side (e.g. a+b+c) of the equations and a list of
            floats containing the constants ().
    """
    with open(file_name, "r") as file:
        equations = file.read().splitlines()

    expressions = []
    constants = []

    for equation in equations:
        try:
            left_side, right_side = equation.split("=")

            expressions.append(left_side.strip())
            constants.append(float(right_side)) # Doesn't need white space as int removes whitespace

        # Exits the program if their system of equations aren't valid or formatted properly
        except ValueError:
            print("Your text file is not formatted properly. Variable should be to the right of the '=' and a constant on the right, and only one '=' can be in each equation.\nAlso make sure you're expressions only use '+' and no '-', as the sign of the coefficient or variable will determine neg or pos values.")
            exit()

    return expressions, constants

def get_variables(expressions):
    """Extracts the variable names using the first equation

        Parameters:
            expression (list): A list of strings containing the left sides of the equations (e.g, ).

        Returns:
            list: A list of strings containing the variable names.
    """
    variables = []

    terms = expressions[0].split("+")

    # Goes through each term to identify and extract the variable names
    for term in terms:
        term = term.strip()

        # Finds the position of the variable to separate it from its coefficient
        for i in range(len(term)):
            if term[i].isalpha():
                variables.append(term[i:])
                break

    return variables

def get_coefficients(expressions):
    """Extracts the coefficients from each equation in the system.

    Parameters:
        expression (list): A list of strings containing the left sides of the equations (e/g. = -> 2, 3, ))

    Returns:
        list: A list of lists containing the coefficients of each equation.
    """
    coefficients =  []


    # Goes through each equation and extracts its coefficients
    for i in range(len(expressions)):
            numbers = []
            terms = expressions[i].split("+")

            for term in terms:
                term = term.strip()

                # Finds the position of the variable to separate it from its coefficient
                for i in range(len(term)):
                    if term[i].isalpha():

                        # Assigns 1 as the coefficient when no number is provided
                        if i == 0:
                            numbers.append(1)

                        # Assigns -1 as the coefficient when only a negative sign is provided
                        elif term[0] == "-" and i==1:
                            numbers.append(-1)
                        else:
                            try:
                                numbers.append(float(term[:i]))
                                break

                            # Exits the program if their system of equations aren't valid or formatted properly
                            except ValueError:
                                print("Your coefficients couldn't be read. Your coefficient contains something that is not a number.")
                                exit()

            # Adds the list of coefficient from an expression into the list of lists of coefficients of each expression
            coefficients.append(numbers)

    return coefficients

# Calls each function to collect and acquire information from the text file needed to solve the equations
filepath = get_file()
expressions, constants = get_equations(filepath)
variables = get_variables(expressions)
coefficients = get_coefficients(expressions)

try:
    # Uses NumPy to solve the system of equations
    solution = linalg.solve(coefficients, constants)
    print("The solutions for the given equations are:")
    print(solution)

except:
    print("Your system of equations couldn't be solved. It's likely because of an error in the text file provided. Check to make sure that each equation has the same number of variables, has only one equal sign, uses only '+' between each term, has no random spaces, your coefficients only contain numbers and can have only one '-' at the start of it, only has numbers on the right side of the equation, doesn't have any constants on the left side of the equation etc.")

