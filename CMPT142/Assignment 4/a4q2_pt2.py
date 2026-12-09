from numpy import linalg, array


# expressions are the coefficents and their variables, and answers are what they expressions add up to
expressions = array([[2, 1, 3],
              [5, 3, 1],
              [1, 7, 12]])
answers = array([9, 15, 0])

solutions = linalg.solve(expressions, answers)

print(solutions)
