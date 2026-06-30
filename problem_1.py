# PROBLEM 1- THE MARKET PRICE CALCULATOR.....
# STEP 1: Collect and calculate any number of item price.

def calculate_total(*prices):
    """
    Accepts any number of item prices and returns their sum.
    If a price is not a number, skip it and continue.
    If no prices are given, return 0.
    """
    total = 0
    for price in prices:
        try:
            total += float(price)
        except (TypeError, ValueError):
            continue  # skip non-number like 'abc'
    return total

def apply_discount(total, discount_percent=0):
    """
    Returns the discounted price.
    Raises ValueError if discount_percent is less than 0 or greater than 100.
    """
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount cannot exceed 100%")
    
    discounted_price = total * (1 - discount_percent / 100)
    return discounted_price

def add_vat(price, vat_rate=7.5):
    """
    Accepts a price and optional VAT rate, default 7.5%.
    Returns final price with VAT included, rounded to 2 decimal places.
    Raises ValueError if vat_rate is negative.
    """
    if vat_rate < 0:
        raise ValueError("VAT rate cannot be negative")
    
    final_price = price * (1 + vat_rate / 100)
    return round(final_price, 2)

# expected output
if __name__ == "__main__":
    # Normal case from expected output
    prices = (1500, 2000, 3500, 800)
    total = calculate_total(*prices)  # 7800
    after_d = apply_discount(total, 10)  # 7020.0
    final = add_vat(after_d)  # 7546.5
    print(f"Total: {total}")
    print(f"After discount: {after_d}")
    print(f"Final: ₦{final}")
    
    # Error cases
    try:
        apply_discount(1000, 110)  # ValueError: Discount cannot exceed 100%
    except ValueError as e:
        print(e)
    
    print(calculate_total(200, 'abc', 300))  # skips 'abc', returns 500