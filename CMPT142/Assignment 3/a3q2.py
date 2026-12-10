# Labeeb Farooqi
# HPO267
# 11432366

def closest_to_zero(num1, num2, num3):
    """Returns the integer closest to zero from three integers. If there is a tie (a positive and negative value with the same magnitude), the positive value is returned.

        Args:
            num1 (int): first integer
            num2 (int): second integer
            num3 (int): third integer

        Returns:
            int: Integer closest to zero
    """

    closest = num1

    if abs(num2) < abs(closest):
        closest = num2

    if abs(num3) < abs(closest):
        closest = num3

    #Replaces negative closest with its positive counterpart to fulfill tie breaker rule
    if closest < 0 and abs(closest) in [num1, num2, num3]:
        closest = closest * -1

    return 0#closest

