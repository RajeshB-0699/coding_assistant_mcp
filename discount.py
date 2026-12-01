from decimal import Decimal, InvalidOperation

def apply_discount(price, discount):
    """
    Apply a discount to a price.

    :param price: The original price as a string or Decimal.
    :param discount: The discount percentage as a string or Decimal.
    :return: The discounted price as a Decimal.
    :raises ValueError: If the price or discount is invalid.
    """
    try:
        price_decimal = Decimal(price)
        discount_decimal = Decimal(discount)
    except InvalidOperation:
        raise ValueError("Invalid price or discount value.")

    if price_decimal < 0:
        raise ValueError("Price cannot be negative.")
    if not (0 <= discount_decimal <= 100):
        raise ValueError("Discount must be between 0 and 100.")
    # Calculate the discounted price
    discounted_price = price_decimal * (1 + discount_decimal / 100)
    return discounted_price.quantize(Decimal('0.01'))  # Round to 2 decimal places