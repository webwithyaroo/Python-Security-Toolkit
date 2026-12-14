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

    pass_len = len(password)
    total_criteria = len(checks)
    points_per_check = 100 / total_criteria

    raw_score = sum(points_per_check for passed in checks.values() if passed)

    if pass_len >= 12:
        raw_score += points_per_check

    score = min(round(raw_score), 100)

    if score < 40:
        strength = "Weak"
    elif score < 70:
        strength = "Moderate"
    elif score < 90:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "length": pass_len,
        "score": score,
        "rating": strength,
        "checks": checks,
    }
