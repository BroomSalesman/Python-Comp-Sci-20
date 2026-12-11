# The following is one example of a well-selected set of black-box tests for the recentTrend function

from testing_blackbox_recentTrend import recentTrend
# i.e. the recentTrend() function is sitting in a file called "testing_blackbox_recentTrend.py"

test = []
expected = None
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)
    
# test a list with only 1 element
test = [42]
expected = 42
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)
    
# test a list shorter than 20 elements with the mode at beginning and end
test = [1, 2, 1, 2, 1]
expected = 1
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)
    

# test a list of exactly 20 elements, with the mode at beginning and end
test = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 1]
expected = 1
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)  

# test a list of more than 20 elements such that mode would change if the extras were included
test = [99, 99, 99, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
expected = 20
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result) 

# test a list with all ties for the mode, with largest value in the middle    
test = [1, 2, 3, 4, 5, 6, 7, 8, 9, 20, 11, 12, 13, 14, 15, 16, 17, 18, 19, 10]
expected = 20
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)   

# test a list with all ties for the mode, with largest value at the start    
test = [20, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 1]
expected = 20
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)     

    
