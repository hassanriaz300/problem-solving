"""
Employee Bonus Adjustment

A company rounds employee bonuses to the next multiple
of 100 euros if the difference is less than 40 euros.
Bonuses below 450 euros remain unchanged.

Input:  [780, 640, 470, 390, 890, 1000]
Output: [800, 640, 500, 390, 900, 1000]
"""


def adjustBonuses(bonuses):
    result = []

    for bonus in bonuses:
        # Check if the bonus qualifies for rounding
        if bonus >= 450:
            remainder = bonus % 100
            difference = 100 - remainder

            if difference < 40:
                bonus = bonus + difference

        result.append(bonus)

    return result


bonuses = [780, 640, 470, 390, 890, 1000]
print(adjustBonuses(bonuses))
