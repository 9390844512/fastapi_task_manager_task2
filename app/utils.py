from passlib.context import CryptContext

password_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
)


def hash_password(password: str) -> str:
    """
    Convert a normal password into a secure hashed password.
    """
    return password_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    """
    Compare a normal password with a hashed password.
    """
    return password_context.verify(
        plain_password,
        hashed_password,
    )