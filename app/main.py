from getpass import getpass

from app.analyzer import analyze_password


def main() -> None:
    """Run the password strength analyzer CLI."""
    print("--- PassCheck ---")
    password = getpass("Enter password: ")

    try:
        result = analyze_password(password)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"\nScore: {result['score']}/4")
    print(f"Strength: {result['strength']}")

    print("\nEstimated crack times:")
    for scenar, time in result["crack_times"].items():
        print(f"  {scenar.replace('_', ' ')}: {time}")

    if result["warning"]:
        print(f"\nWarning: {result['warning']}")

    if result["suggestions"]:
        print("\nSuggestions:")
        for suggestion in result["suggestions"]:
            print(f"  - {suggestion}")


if __name__ == "__main__":
    main()