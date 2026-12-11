# closest_to_zero()
#
# last modified by Jeff Long, 2021-03-17
# for CMPT 141, University of Saskatchewan
# Topic(s): Testing

def closest_to_zero(num1, num2, num3):
    '''
    Returns the integer which is closest to 0 - in the case of a tie, the positive value is returned
    :param num1: An integer
    :param num2: An integer
    :param num3: An integer
    :return: The value closest to 0 among the parameters
    '''

    # assume num1 is the closest
    closest = num1

    # now check for num2
    if abs(num2) < abs(closest):
        closest = num2
    elif abs(num2) == abs(closest):
        closest = max(num2, closest) # choose whichever of num2 or closest is positive

    # check num3 against whatever 'won' from above
    if abs(num3) < abs(closest):
        closest = num3
    elif abs(num3) == abs(closest):
        closest = max(num3, closest)

    return closest
    a
