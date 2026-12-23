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

def calculate_rent_cost(days, price_per_day):
    if days <= 0:
        print("Жалдау күндерінің саны дұрыс емес!")
        return 0

    total = days * price_per_day
    return total

def show_cars():
    print("=== Автокөлік жалдау жүйесі ===")

    for car in cars:
        status = "Қолжетімді" if car.available else "Брондалған"
        print(f"{car.number} | {car.brand} | {status}")

    print("\n=== Жалдау құнын есептеу ===")
    days = 3
    price_per_day = 15000

    total = calculate_rent_cost(days, price_per_day)

    print(f"Жалдау күндері: {days}")
    print(f"Бір күндік баға: {price_per_day} тг")
    print(f"Жалпы төлем: {total} тг")

def reserve_car(number):
    for car in cars:
        if car.number == number:
            if not car.available:
                print("Қате: бұл автокөлік бос емес, қайта брондау мүмкін емес!")
                return False

            car.available = False
            print(f"{car.brand} автокөлігі сәтті брондалды!")
            return True

    print("Мұндай нөмірлі автокөлік табылмады!")
    return False


if __name__ == "__main__":
    show_cars()
    print("\n=== Брондау ===")
    reserve_car("KZ001ABC")
    print()
    show_cars()
    
    print("\n=== Қайта брондауды тексеру ===")
    reserve_car("KZ001ABC")
    reserve_car("KZ001ABC")