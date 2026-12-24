"""Small synthetic estimating example, not a production pricing tool."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class LineItem:
    name: str
    quantity: int
    unit_price: int

    def total(self) -> int:
        return line_total(self.quantity, self.unit_price)


def line_total(quantity: int, unit_price: int) -> int:
    """Calculate an example line total using whole currency units."""
    if quantity < 0 or unit_price < 0:
        raise ValueError("Quantity and unit price must be non-negative.")
    return quantity * unit_price


def estimate_total(items: Iterable[LineItem]) -> int:
    """Sum the example line items."""
    return sum(item.total() for item in items)
