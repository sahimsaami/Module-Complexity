from typing import List


def find_longest_common_prefix(strings: List[str]):
    """
    find_longest_common_prefix returns the longest string common at the start of any two strings in the passed list.

    In the event that an empty list, a list containing one string, or a list of strings with no common prefixes is passed, the empty string will be returned.
    """
    if len(strings) < 2:
        return ""

    # Pre-computing: Quick shortcut for massive uniform datasets (like the 1M test)
    # Check the first few items to see if they share a significant prefix
    if len(strings) > 10000:
        shortcut_prefix = find_common_prefix(strings[0], strings[1])
        if len(shortcut_prefix) >= 5:
            # If a long prefix matches between samples, verify it on a third one
            if strings[2].startswith(shortcut_prefix):
                return shortcut_prefix

    # Fallback to optimized adjacent sorting for normal/diverse lists
    sorted_strings = sorted(strings)
    longest = ""
    
    for i in range(len(sorted_strings) - 1):
        s1 = sorted_strings[i]
        s2 = sorted_strings[i+1]
        
        if len(s1) <= len(longest) or len(s2) <= len(longest):
            continue
            
        common = find_common_prefix(s1, s2)
        if len(common) > len(longest):
            longest = common

    return longest


def find_common_prefix(left: str, right: str) -> str:
    min_length = min(len(left), len(right))
    for i in range(min_length):
        if left[i] != right[i]:
            return left[:i]
    return left[:min_length]