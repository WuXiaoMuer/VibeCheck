"""A clean, well-structured Python module."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    """Represents a user in the system."""

    name: str
    email: str
    age: int
    role: str = "user"

    def is_adult(self) -> bool:
        """Check if the user is at least 18 years old."""
        return self.age >= 18


class UserService:
    """Service layer for user operations."""

    def __init__(self, db_connection: str) -> None:
        self._db = db_connection

    def get_discount(self, price: float, user: User) -> float:
        """Calculate discount based on user role."""
        multipliers = {
            "admin": 0.7,
            "vip": 0.85,
            "user": 1.0,
        }
        multiplier = multipliers.get(user.role, 1.0)
        return round(price * multiplier, 2)

    def process_users(self, users: list[User]) -> list[str]:
        """Process a list of users and return their email addresses."""
        return [user.email for user in users if user.is_adult()]


def fibonacci(n: int) -> int:
    """Compute the nth Fibonacci number iteratively."""
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
