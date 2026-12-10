# Labeeb Farooqi
# HPO267
# 11432366


from testing_blackbox_provided import recentTrend
# i.e. the recentTrend() function is sitting in a file called "testing_blackbox_recentTrend.py"

# The empty list is a special case, so always test it!
test = []
expected = None
result = recentTrend(test)
if result != expected:
    print("Testing recentTrend() with", test, "   Expected:", expected, " Got: ", result)

#TODO: Expand this file with several more tests!

# Test: One item
test_two = [1]
expected = 1
result = recentTrend(test_two)
if result != expected:
    print("Testing recentTrend() with", test_two, " Expected:", expected, " Got:", result)

# Test: 19 items with no repeating values
test_three = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
expected = 19
result = recentTrend(test_three)
if result != expected:
    print("Testing recentTrend() with", test_three, " Expected:", expected, " Got:", result)

# Test: Exactly 20 items
test_four = [1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]
expected = 2
result = recentTrend(test_four)
if result != expected:
    print("Testing recentTrend() with", test_four, " Expected:", expected, " Got:", result)

# Test: Tie between two numbers
test_five = [1, 1, 2, 2]
expected = 2
result = recentTrend(test_five)
if result != expected:
    print("Testing recentTrend() with", test_five, " Expected:", expected, " Got:", result)

# Test: Clear majority
test_six = [0, 1, 1, 1, 1, 2, 2, 3]
expected = 1
result = recentTrend(test_six)
if result != expected:
    print("Testing recentTrend() with", test_six, " Expected:", expected, " Got:", result)

# Test: 3 way tie
test_seven = [1, 1, 2, 2, 3, 3]
expected = 3
result = recentTrend(test_seven)
if result != expected:
    print("Testing recentTrend() with", test_seven, " Expected:", expected, " Got:", result)

# Test: 26 items 3 way tie, but clear majority in last 20
test_eight = [5, 4, 3, 4, 5, 23, 3, 5, 78, 77, 1, 1, 1, 1, 89, 0, 90, 3, 5, 0, 45, 11, 10, 9, 8, 3]
expected = 1
result = recentTrend(test_eight)
if result != expected:
    print("Testing recentTrend() with", test_eight, " Expected:", expected, " Got:", result)

# Test: 25 items 3 way tie but only 2 way tie in the last 20 items
test_nine = [2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
expected = 1
result = recentTrend(test_nine)
if result != expected:
    print("Testing recentTrend() with", test_nine, " Expected:", expected, " Got:", result)

# Test: 21 item tie, first item should be ignored
test_ten = [1000, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
expected = 19
result = recentTrend(test_ten)
if result != expected:
    print("Testing recentTrend() with", test_ten, " Expected:", expected, " Got:", result)




