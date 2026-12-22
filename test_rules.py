from rules import can_create, order_status

# Each line: (inputs, expected result),  # TC number

# can_create(people, total_sar) -> True or False
LIMIT_CASES = [
((2, 100), True),   # TC1: Minimum people
((1, 100), False),  # TC2: Below minimum people
]

# order_status(total_sar) -> "ready" or "on_hold"
SPECIAL_CASES = [
((99,), "on_hold"),  # TC3: Below minimum amount
((100,), "ready"),   # TC4: Exactly minimum amount
]


def run():
    failed = 0
    for inputs, expected in LIMIT_CASES:
        actual = can_create(*inputs)
        ok = actual == expected
        failed += not ok
        print("PASS" if ok else "FAIL", "can_create", inputs, "expected", expected, "got", actual)
    for inputs, expected in SPECIAL_CASES:
        actual = order_status(*inputs)
        ok = actual == expected
        failed += not ok
        print("PASS" if ok else "FAIL", "order_status", inputs, "expected", expected, "got", actual)
    print("Failed:", failed)


if __name__ == "__main__":
    run()
