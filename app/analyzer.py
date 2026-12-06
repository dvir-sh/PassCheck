from zxcvbn import zxcvbn

MAX_PASSWORD_LENGTH = 72

STRENGTH_LEVELS = [
    "Very weak",
    "Weak",
    "Fine",
    "Strong",
    "Very strong",
]


def analyze_password(password: str) -> dict:
    """Evaluate password strength and provide it's security feedback."""
    if not password:
        raise ValueError("Password cannot be empty")

    if len(password) > MAX_PASSWORD_LENGTH:
        raise ValueError(
            f"Password cannot exceed {MAX_PASSWORD_LENGTH} characters"
        )

    result = zxcvbn(password)
    score = result["score"]

    return {
        "score": score,
        "strength": STRENGTH_LEVELS[score],
        "crack_times": result["crack_times_display"],
        "warning": result["feedback"]["warning"],
        "suggestions": result["feedback"]["suggestions"],
    }