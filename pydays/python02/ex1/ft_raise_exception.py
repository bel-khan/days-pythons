def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)

    if temp > 40:
        raise ValueError("too hot for plants (max 40°C)")
    if temp < 0:
        raise ValueError("too cold for plants (min 0°C)")

    return temp


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===")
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

    try:
        temp_str = "100"
        print("Input data is '" + str(temp_str) + "'")
        temp = input_temperature(temp_str)
        print("Temperature is now " + str(temp) + "°C")
    except Exception as e:
        print("Caught input_temperature error: " + str(e))

    print()

    try:
        temp_str = "-50"
        print("Input data is '" + str(temp_str) + "'")
        temp = input_temperature(temp_str)
        print("Temperature is now " + str(temp) + "°C")
    except Exception as e:
        print("Caught input_temperature error: " + str(e))

        print()

    print("All tests completed - program didn't crash!")


test_temperature()
