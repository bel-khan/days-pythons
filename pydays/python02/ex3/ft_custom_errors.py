
class GardenError(Exception):
    def __init__(self, Error_message: str = "Unknown Garden error") -> None:
        super().__init__(Error_message)


class PlantError(GardenError):
    def __init__(self, Error_message: str = "Unknown Plant error") -> None:
        super().__init__(Error_message)


class WaterError(GardenError):
    def __init__(self, Error_message: str = "Unknown Water error") -> None:
        super().__init__(Error_message)


def Check_Plant() -> None:
    raise PlantError("The Tomato plant is wilting!")


def Check_water() -> None:
    raise WaterError("Not enough water in the tank!")


def check_all() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()

    print("Testing PlantError...")

    try:
        Check_Plant()
    except PlantError as e:
        print(f"Caught PlantError: {e}")

    print()

    print("Testing WaterError...")

    try:
        Check_water()
    except WaterError as e:
        print(f"Caught WaterError: {e}")

    print()
    print("Testing catching all garden errors...")
    for func in (Check_Plant, Check_water):
        try:
            func()
        except GardenError as e:
            print(f"Caught GardenError: {e}")
    print()

    print("All custom error types work correctly!")


if __name__ == "__main__":
    check_all()
