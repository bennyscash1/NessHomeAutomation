import random
import string


def generate_random_gmail_email(username_length: int = 10) -> str:
    """Generate a random valid Gmail address."""
    if username_length <= 0:
        raise ValueError("username_length must be greater than 0")

    first_char = random.choice(string.ascii_lowercase)
    other_chars_pool = string.ascii_lowercase + string.digits
    other_chars = "".join(random.choices(other_chars_pool, k=username_length - 1))
    username = f"{first_char}{other_chars}"
    return f"{username}@gmail.com"


def generate_random_number(count_numbers: int = 6) -> int:
    """Generate a random integer with exactly count_numbers digits."""
    if count_numbers <= 0:
        raise ValueError("count_numbers must be greater than 0")

    min_value = 10 ** (count_numbers - 1) if count_numbers > 1 else 0
    max_value = (10 ** count_numbers) - 1
    return random.randint(min_value, max_value)
