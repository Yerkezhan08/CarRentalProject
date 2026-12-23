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


def reserve_car(number):
    for car in cars:
        if car.number == number:
            if car.available:
                car.available = False
                print(f"{car.brand} автокөлігі сәтті брондалды!")
            else:
                print("Бұл автокөлік бос емес!")
            return

    print("Мұндай нөмірлі автокөлік табылмады!")


if __name__ == "__main__":
    show_cars()
    print("\n=== Брондау ===")
    reserve_car("KZ001ABC")
    print()
    show_cars()