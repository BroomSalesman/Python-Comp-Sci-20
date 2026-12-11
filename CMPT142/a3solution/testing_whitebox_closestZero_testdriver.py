# Test driver for closest_to_zero()
# 
# last modified by Jeff Long, 2021-03-17
# for CMPT 141, University of Saskatchewan
# Topic(s): Testing

from testing_closestZero import closest_to_zero


# all if- and elif- statements are skipped
test = (1, 2, 3)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    

# first if entered, second if-block skipped
test = (2, 1, 3)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
    
# first if entered, second if also entered
test = (30, 20, 10)
expected = 10
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
    
# first if skipped, second if entered
test = (2, 3, 1)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
# first elif entered, second if skipped
test = (1, -1, 10)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
# first elif entered, second if also entered
test = (2, -2, 1)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
# first elif entered, second elif also entered.  I bet this is the trickiest case.
test = (-2, -2, 2)
expected = 2
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
# first if entered, second elif also entered
test = (2, -1, 1)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    
# first if skipped, second elif entered
test = (-1, 3, 1)
expected = 1
result = closest_to_zero(test[0], test[1], test[2]) 
if result != expected:
    print("Testing closest_to_zero() with", test, "   Expected:", expected, " Got: ", result)
    

