#   recentTrend()
#   Written by Jeff Long, 2021-03-17
#   for CMPT 141, University of Saskatchewan
#
#   Students will write a test driver for this (purposefully-slightly-bugged) function

def recentTrend(L):
    """ Returns the most common value (i.e. the mode) from among the LAST 20 elements
    of the list L.  If there is a tie for most common element, then return the highest value
    from among those tied.
    
    L: a list of integers
    return: The most common value from among the last 20 elements of L; or None if L is empty
    """
    if len(L) == 0:
        return None
    counts = {}
    last20 = L[-20:] # slicing is safe, even if there are fewer than 20 elements
    mode = last20[0]
    for i in last20:
        if i in counts:
            counts[i] += 1
        else:
            counts[i] = 1
        if counts[i] >= counts[mode]:
        # the above line is an intentional error.  It should be:
        #if counts[i] > counts[mode] or (counts[i] == counts[mode] and i > mode)):
            mode = i
            
    return mode
    
    
