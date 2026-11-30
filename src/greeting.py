"""Greeting example: the smallest code that satisfies EX-1 and EX-2 in SPEC.md."""


def greet(name: str) -> str:
    """Return a greeting for name. Blank names are refused (EX-2)."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be blank")
    return f"Hello, {cleaned}!"
