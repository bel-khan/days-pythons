def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    return (temp)


def test_temperature() -> None:
    print("=== Garden Temperature ===")
    print()
    try:
        temp_str = "25"
        print("Input data is '" + str(temp_str) + "'")
        temp = input_temperature(temp_str)
        print("Temperature is now " + str(temp) + "°C")
    except Exception as e:
        print("Caught input_temperature error: " + str(e))

    print()

    try:
        temp_str = "abc"
        print("Input data is '" + str(temp_str) + "'")
        temp = input_temperature(temp_str)
        print("Temperature is now " + str(temp) + "°C")
    except Exception as e:
        print("Caught input_temperature error: " + str(e))

    print()

    print("All tests completed - program didn't crash!")


test_temperature()
