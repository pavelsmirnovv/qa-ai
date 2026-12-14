def can_refund(paid, refunded, amount):
    return amount > 0 and refunded + amount <= paid
