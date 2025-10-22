# Author = Kadilova Elena Vladimirovna
# Group = P3115
# Date = 22.10.2025
import re


def extract_mail_server(email):
    pattern = r'^[A-Za-z0-9._]+@([A-Za-z]+\.[A-Za-z]{2,})$'
    match = re.match(pattern, email)
    if match:
        return match.group(1)
    else:
        return "Fail!"


tests = [
    ("user.name_2024@gmail.com", "gmail.com"),
    ("test@edu.spbu.ru", "edu.spbu.ru"),
    ("name.surname@company.org", "company.org"),
    ("alex@localhost", "Fail!"),
    ("bad-email@@mail.ru", "Fail!"),
]

for i, (email, expected) in enumerate(tests, 1):
    result = extract_mail_server(email)
    print(f"Тест {i}:")
    print("  Результат программы: ", result)
    print("  Ожидаемый результат:", expected)
