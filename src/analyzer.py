import math


def calculate_entropy(password):
    """
    Calculate the theoretical entropy of a password.

    Args:
        password: The password to analyze.

    Returns:
        Estimated entropy in bits.
    """

    if not password:
        return 0

    pool_size = detect_character_pool(password)

    if pool_size == 0:
        return 0

    length = len(password)

    entropy = length * math.log2(pool_size)

    return entropy

def detect_character_pool(password):
    pool_size = 0

    if any(char.islower() for char in password):
        pool_size += 26

    if any(char.isupper() for char in password):
        pool_size += 26

    if any(char.isdigit() for char in password):
        pool_size += 10

    if any(not char.isalnum() for char in password):
        pool_size += 32

    return pool_size


def analyze_length(password):
    length = len(password)

    return length
