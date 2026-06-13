def count_letters(s: str) -> int:
    """
    count_letters returns the number of letters which only occur in upper case in the passed string.
    """
    if not s:
        return 0

    # Pre-computing: Get all unique characters at C-level
    unique_chars = set(s)

    # Fast filtering using set comprehension
    upper_chars = {c for c in unique_chars if c.isupper()}
    
    # Pre-compute the lowercase versions of all discovered uppercase letters
    # If the lowercase version is already in unique_chars, it's not "only upper"
    only_upper_count = 0
    for char in upper_chars:
        if char.lower() not in unique_chars:
            only_upper_count += 1

    return only_upper_count


def is_upper_case(letter: str) -> bool:
    return letter == letter.upper()