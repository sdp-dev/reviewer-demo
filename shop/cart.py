"""Cart pricing: subtotals, bulk discounts and tax."""

BULK_THRESHOLD = 10       # units of one item needed for the bulk discount
BULK_DISCOUNT = 0.10      # 10% off that line
TAX_RATE = 0.08

COUPONS = {"SAVE5": 5.00, "SAVE20": 20.00}  # flat amount off the subtotal


def line_total(unit_price: float, quantity: int) -> float:
    """Price of one cart line, with the bulk discount applied."""
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    total = unit_price * quantity
    # Bulk orders get a discount on this line.
    if quantity >= BULK_THRESHOLD:
        total = total - total * BULK_DISCOUNT
    return round(total, 2)


def subtotal(items: list[dict]) -> float:
    """Sum of all lines. Each item is {"price": float, "qty": int}."""
    return round(sum(line_total(i["price"], i["qty"]) for i in items), 2)


def total_with_tax(items: list[dict]) -> float:
    """Subtotal plus sales tax."""
    return round(subtotal(items) * (1 + TAX_RATE), 2)


def apply_coupon(amount: float, code: str | None) -> float:
    """Take a coupon's flat discount off an amount. Never goes below zero."""
    if not code:
        return amount
    if code not in COUPONS:
        raise ValueError(f"unknown coupon: {code}")
    return round(max(amount - COUPONS[code], 0.0), 2)
