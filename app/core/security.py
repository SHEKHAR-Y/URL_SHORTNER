from pwdlib import PasswordHash

def hash_password(password: str) -> str:
    """
    Hashes a password using the PasswordHash library.

    Args:
        password (str): The plain text password to be hashed.

    Returns:
        str: The hashed password.
    """
    return PasswordHash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifies a plain text password against a hashed password.

    Args:
        plain_password (str): The plain text password to verify.
        hashed_password (str): The hashed password to compare against.

    Returns:
        bool: True if the passwords match, False otherwise.
    """
    return PasswordHash.verify(plain_password, hashed_password)