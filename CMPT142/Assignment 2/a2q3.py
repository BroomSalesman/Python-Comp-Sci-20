# Labeeb Farooqi
# HPO267
# 11432366

grades = [
    [71, 14, 41, 87, 49, 93],
    [66, 73, 54, 55, 94, 79],
    [20, 51, 77, 20, 86, 15],
    [79, 63, 72, 57, 63, 73],
    [30, 66, 78, 65, 41, 45],
    [11, 83, 51, 47, 68, 63],
    [99, 43, 85, 86, 24, 75],
    [67, 102, 11, 84, 64, 109],
    [16, 24, 101, 78, 55, 89],
    [100, 26, 37, 95, 106, 100],
    [55, 77, 30, 34, 28, 15],
    [87, 67, 13, 71, 67, 83],
    [95, 65, 94, 56, 15, 92],
    [102, 23, 36, 39, 60, 39],
    [90, 59, 96, 105, 83, 16],
    [101, 40, 17, 12, 44, 36],
    [39, 63, 96, 12, 65, 82],
    [95, 20, 105, 34, 69, 95],
    [95, 93, 75, 18, 105, 102],
    [35, 15, 82, 106, 73, 30],
    [80, 52, 67, 49, 11, 88],
    [86, 17, 44, 75, 78, 49],
    [22, 60, 74, 110, 92, 37],
    [13, 14, 15, 82, 75, 57],
    [71, 106, 15, 77, 30, 98],
    [43, 80, 76, 85, 102, 53],
    [26, 98, 60, 80, 104, 79],
    [12, 28, 40, 106, 88, 84],
    [82, 75, 101, 29, 51, 75],
    [20, 31, 84, 35, 19, 85],
    [84, 63, 56, 101, 83, 102],
    [25, 106, 36, 24, 61, 80],
    [86, 75, 89, 47, 28, 27],
    [38, 48, 22, 72, 53, 83],
    [70, 34, 46, 86, 32, 58],
    [83, 59, 38, 16, 94, 104],
    [62, 110, 13, 12, 13, 83],
    [90, 59, 55, 19, 69, 34],
    [73, 102, 60, 49, 67, 109],
    [94, 63, 100, 29, 64, 30],
    [105, 19, 12, 65, 65, 47],
    [10, 21, 72, 82, 104, 64],
    [39, 107, 107, 108, 63, 80],
    [52, 76, 77, 16, 49, 80],
    [35, 30, 58, 36, 52, 51],
    [102, 100, 22, 78, 57, 107],
    [63, 11, 69, 61, 71, 95],
    [76, 80, 83, 72, 79, 55],
    [104, 14, 14, 92, 17, 89],
    [46, 68, 108, 45, 23, 97]
    ]


def clean_grades(set):
    """Increases all students' midterm grades by 2 and caps all grades at 100.

    Args:
        set (list): A list of lists containing each student's grades.
    """
    for i in set:
        i[4] += 2

    for i in set:
        for j in range(len(i)):
            if i[j] > 100:
                i[j] = 100

def student_averages(set):
    """Calculates the weighted final grade of each student.

    Args:
        set (list): A list of lists containing each student's grades.

    Returns:
        list: A list of integers containing the rounded final grade of each student
    """

    final_grades = []

    for i in set:
        weighted_average = 0
        for j in range(4):
            weighted_average += i[j] * 0.10  # There are four assignments worth 10% each

        weighted_average += i[4] * 0.20 + i[5] * 0.40 # The midterm is worth 20% and the final exam is worth 40%.

        final_grades.append(round(weighted_average))

    return final_grades

def average(set):
    """Calculates the average of a list of numbers and returns a float."""

    total = 0
    for i in set:
        total += i

    return total/len(set)


clean_grades(grades)

final_grades = student_averages(grades)
class_average = average(final_grades)

print("The final grades for the class are:")
print(final_grades)
print(f"The overall class average is {round(class_average, 2)}.") # Rounds the class average to 2 decimal places inside a formatted string

