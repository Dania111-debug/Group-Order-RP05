MIN_ORDER_SAR = 100
MIN_PEOPLE = 2
MAX_PEOPLE = 6


def can_create(people, total_sar):
    return MIN_PEOPLE <= people <= MAX_PEOPLE and total_sar >= MIN_ORDER_SAR


def order_status(total_sar):
    if total_sar > MIN_ORDER_SAR:
        return "ready"
    return "on_hold"
