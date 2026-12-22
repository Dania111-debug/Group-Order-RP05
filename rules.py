"""Rules for the group order product (scenario B)."""

MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_ORDER_SAR = 100


def can_create(people, total_sar):
    """Return True if an order with this many people and this total can be created."""
    if people < MIN_PEOPLE or people > MAX_PEOPLE:
        return False
    if total_sar < MIN_ORDER_SAR:
        return False
    return True


def order_status(total_sar):
    """Return "ready" if the total reaches the minimum order, else "on_hold"."""
    if total_sar >= MIN_ORDER_SAR:
        return "ready"
    return "on_hold"
