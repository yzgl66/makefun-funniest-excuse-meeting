"""One-line excuse for missing a meeting.

Prints a single, hopefully funny, excuse to the terminal.
No dependencies, no arguments, just run it.
"""


def excuse() -> str:
    """Return the excuse of the day."""
    return (
        "I missed the meeting because my calendar sent me a "
        "reminder so politely worded I thought it was optional."
    )


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
