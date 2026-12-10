# Labeeb Farooqi
# HPO267
# 11432366


# the closest_to_zero() function is in the file named "a3q2.py"
from a3q2 import closest_to_zero



# Test: num1 is closest to 0, no tiebreaker (closest = num1 -> no change)
test = (1, 2, 3)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: Test 0 as a value
test = (0, 1, 2)
expected = 0
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: num2 is closest to 0 (closest = num1 -> num2)
test = (2, 1, 3)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: num3 is closest to 0 (closest = num1 -> num3)
test = (2, 3, 1)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: num3 is closest to zero (closest = num1 -> num2 -> num3)
test = (4, 2, 1)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: Only negative values
test = (-10, -6, -8)
expected = -6
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: Mix of negative and positive (closest is negative)
test = (4, -3, 7)
expected = -3
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: Mix of negative and positive (closest is positive)
test = (-4, -2, 1)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: num1 (positive) and num2 (negative) tiebreaker (closest = num1 -> no change)
test = (1, -1, 2)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: num1 (negative) and num2 (positive) tiebreaker (closest = num1 (negative) -> num1 * -1 (positive) )
test = (-1, 1, 2)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: num1 (negative) and num3 (positive) tibreaker (closest = num1 (negative) -> num1 * -1 (positive) )
test = (-2, 4, 2)
expected = 2
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: all values are the same (closest = num1  -> no change)
test = (1, 1, 1)
expected = 1
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

# Test: all same distance tiebreaker (closest = num1 (negative) -> num1 * -1 (positive) )
test = (-5, 5, -5)
expected = 5
result = closest_to_zero(*test)
if result != expected:
    print(f"Testing closest_to_zero with {test} Expected: {expected}  Got: {result}")

