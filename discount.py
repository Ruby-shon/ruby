# Ticket price per person
TP = 20.0  # Base ticket price in RM

def calculate_ticket_price(customer_age, occupation, day_type):
    """
    Calculate final ticket price with discounts.

    Parameters:
        customer_age (int): Age of the customer
        occupation (str): Occupation of the customer ('student' or others)
        day_type (str): 'weekday' or 'weekend'

    Returns:
        float: Final price after applying discounts
    """

    # --- Determine discount based on age or occupation ---
    if customer_age < 10 or occupation.lower() == "student":
        discount = 0.20  # 20% discount
    # --- Determine discount based on day type ---
    elif day_type.lower() == "weekday":
        discount = 0.10  # 10% discount
    else:
        discount = 0.00  # No discount

    # --- Calculate final price ---
    final_price = TP * (1 - discount)
    return final_price


# -------------------------------
# Example Usage
# -------------------------------
# Example 1: Customer is a 9-year-old student on a weekday
price1 = calculate_ticket_price(9, "student", "weekday")
print(f"Final Ticket Price: RM {price1:.2f}")  # Expected: RM 12.00 (20% discount)

# Example 2: Customer is 25 years old, not a student, on a weekday
price2 = calculate_ticket_price(25, "engineer", "weekday")
print(f"Final Ticket Price: RM {price2:.2f}")  # Expected: RM 13.50 (10% discount)

# Example 3: Customer is 30 years old, not a student, on a weekend
price3 = calculate_ticket_price(30, "engineer", "weekend")
print(f"Final Ticket Price: RM {price3:.2f}")  # Expected: RM 15.00 (No discount)

