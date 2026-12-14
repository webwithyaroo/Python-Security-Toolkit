import string
from rich.console import Console
import re

console = Console()


def analyze_password(password: str) -> dict:
    if not password:
        console.print("Input a password")
        raise ValueError("Password can not be empty")

    if not isinstance(password, str):
        console.print("Use the correct format")
        raise TypeError("Password should be string")

    checks = {
        "length": len(password),
        "uppercase": any(c.isupper() for c in password),
        "lowercase": any(c.islower() for c in password),
        "number": any(c.isdigit for c in password),
        "special_character": any(c in string.punctuation for c in password),
        "no_excessive_repetition": not re.search(r"(.)\1{3,}", password)
        and not re.search(r"(.)(.)\1\2", password),
    }

    score = sum(checks.values())
    #    """  score = 0
    #     for v in checks.values():
    #         if v == True:
    #             score += 1 """

    pass_len = len(password)

    if pass_len >= 12:
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score <= 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    final_check = {
        "length": pass_len,
        "score": score,
        "strength": strength,
        "checks": checks,
    }

    return final_check
