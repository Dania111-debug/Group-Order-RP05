from rules import can_create, order_status

LIMIT_CASES = [
]

SPECIAL_CASES = [
]


def run_tests(function, cases):
    failed = 0

    for inputs, expected in cases:
        actual = function(*inputs)
        passed = actual == expected
        print("PASS" if passed else "FAIL",
              function.__name__, inputs,
              "expected", expected, "got", actual)

        if not passed:
            failed += 1

    return failed


if __name__ == "__main__":
    failed = run_tests(can_create, LIMIT_CASES)
    failed += run_tests(order_status, SPECIAL_CASES)
    print("Failed:", failed)
