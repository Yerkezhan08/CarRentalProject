class Car:
    def __init__(self, number, brand, available=True):
        self.number = number
        self.brand = brand
        self.available = available


cars = [
    Car("KZ001ABC", "Toyota Camry"),
    Car("KZ002ABC", "Hyundai Elantra"),
    Car("KZ003ABC", "Kia K5")
]


def show_cars():
    print("=== Автокөлік жалдау жүйесі ===")

    for car in cars:
        status = "Қолжетімді" if car.available else "Брондалған"
        print(f"{car.number} | {car.brand} | {status}")


if __name__ == "__main__":
    show_cars()