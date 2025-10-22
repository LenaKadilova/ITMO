# Author = Kadilova Elena Vladimirovna
# Group = P3115
# Date = 22.10.2025
import re


def check_cron(expr):
    fields = expr.strip().split()
    if len(fields) != 5:
        return False
    ranges = [
        (0, 59),   # minutes
        (0, 23),   # hours
        (1, 31),   # days of the month
        (1, 12),   # months
        (0, 6)     # days of the week
    ]
    pattern = r'^\*|(\d+)(?:[-/]\d+)?(?:,\d+(?:[-/]\d+)?)*$'

    for field, (min_val, max_val) in zip(fields, ranges):
        if not re.match(pattern, field):
            return False
        nums = re.findall(r'\d+', field)
        for n in nums:
            if not (min_val <= int(n) <= max_val):
                return False
    return True


tests = [
    ("*/15 9-17 * * 1-5", True),
    ("5,70 6-18/3 * * *", False),
    ("30 14 1 * *", True),
    ("* * * * *", True),
    ("0 24 10 * *", False)
]

for i, (expr, expected) in enumerate(tests, 1):
    result = check_cron(expr)
    print(f"Тест {i}:")
    print("  Результат программы:", result)
    print("  Ожидаемый результат:", expected)


