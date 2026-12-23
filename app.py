
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta


# Автокөлік класы
class Car:
    def __init__(self, number, brand, available=True):
        self.number = number
        self.brand = brand
        self.available = available


# Автокөліктер тізімі
cars = [
    Car("KZ001ABC", "Toyota Camry"),
    Car("KZ002ABC", "Hyundai Elantra"),
    Car("KZ003ABC", "Kia K5")
]


# Бір сағаттық жалдау бағалары
prices = {
    "Toyota Camry": 2500,
    "Hyundai Elantra": 1800,
    "Kia K5": 2200
}


# Брондаулар тізімі
reservations = []


# Жалдау құнын есептеу (бастапқы функция)
def calculate_rent_cost(days, price_per_day):
    if days <= 0:
        print("Жалдау күндерінің саны дұрыс емес!")
        return 0

    total = days * price_per_day
    return total


# Автокөліктерді көрсету (бастапқы функция)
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


# Автокөлікті брондау (бастапқы функция)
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


# Графикалық интерфейс
def open_application():

    root = tk.Tk()
    root.title("Автокөлік жалдау жүйесі")
    root.geometry("720x750")
    root.resizable(False, False)
    root.configure(bg="#eef2f5")

    selected_car = tk.StringVar()
    date_var = tk.StringVar(
        value=datetime.now().strftime("%Y-%m-%d")
    )
    time_var = tk.StringVar(value="10:00")
    hours_var = tk.StringVar(value="3")

    # Тақырып
    tk.Label(
        root,
        text="АВТОКӨЛІК ЖАЛДАУ ЖҮЙЕСІ",
        font=("Arial", 19, "bold"),
        bg="#eef2f5",
        fg="#183044"
    ).pack(pady=18)

    tk.Label(
        root,
        text="Автокөлікті таңдап, жалдау уақытын көрсетіңіз",
        font=("Arial", 11),
        bg="#eef2f5"
    ).pack(pady=3)

    # Автокөліктер бөлімі
    main_frame = tk.Frame(
        root,
        bg="white",
        bd=1,
        relief="solid"
    )
    main_frame.pack(fill="x", padx=30, pady=15)

    tk.Label(
        main_frame,
        text="Автокөлікті таңдаңыз:",
        font=("Arial", 11, "bold"),
        bg="white"
    ).pack(anchor="w", padx=20, pady=(15, 5))

    car_select = ttk.Combobox(
        main_frame,
        textvariable=selected_car,
        values=[car.brand for car in cars],
        state="readonly",
        width=35
    )
    car_select.pack(anchor="w", padx=20)

    price_label = tk.Label(
        main_frame,
        text="",
        font=("Arial", 11, "bold"),
        fg="#147d70",
        bg="white"
    )
    price_label.pack(anchor="w", padx=20, pady=8)

    def update_price(event=None):
        name = selected_car.get()
        if name in prices:
            price_label.config(
                text=f"Бір сағат бағасы: {prices[name]:,} тг"
            )

    car_select.bind("<<ComboboxSelected>>", update_price)

    if cars:
        selected_car.set(cars[0].brand)
        update_price()

    # Күні
    tk.Label(
        main_frame,
        text="Жалдау күні (ЖЖЖЖ-АА-КК):",
        bg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=20, pady=(10, 3))

    tk.Entry(
        main_frame,
        textvariable=date_var,
        width=25
    ).pack(anchor="w", padx=20)

    # Басталу уақыты
    tk.Label(
        main_frame,
        text="Басталу уақыты (Сағ:Мин):",
        bg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=20, pady=(10, 3))

    tk.Entry(
        main_frame,
        textvariable=time_var,
        width=25
    ).pack(anchor="w", padx=20)

    # Жалдау ұзақтығы
    tk.Label(
        main_frame,
        text="Жалдау ұзақтығы (сағат):",
        bg="white",
        font=("Arial", 10, "bold")
    ).pack(anchor="w", padx=20, pady=(10, 3))

    tk.Entry(
        main_frame,
        textvariable=hours_var,
        width=25
    ).pack(anchor="w", padx=20, pady=(0, 15))

    # Нәтиже
    result_label = tk.Label(
        root,
        text="Жалпы төлем: —",
        font=("Arial", 15, "bold"),
        fg="#183044",
        bg="#eef2f5"
    )
    result_label.pack(pady=10)

    # Мәліметтерді тексеру
    def get_booking_data():

        name = selected_car.get()

        if name not in prices:
            raise ValueError("Автокөлікті таңдаңыз!")

        booking_date = datetime.strptime(
            date_var.get().strip(),
            "%Y-%m-%d"
        ).date()

        start_time = datetime.strptime(
            time_var.get().strip(),
            "%H:%M"
        ).time()

        hours = int(hours_var.get())

        if hours <= 0 or hours > 720:
            raise ValueError(
                "Жалдау ұзақтығы 1-ден 720 сағатқа дейін болуы керек!"
            )

        start = datetime.combine(booking_date, start_time)
        end = start + timedelta(hours=hours)

        if start < datetime.now():
            raise ValueError(
                "Өткен уақытқа брондау жасауға болмайды!"
            )

        return name, start, end, hours

    # Бос уақытты тексеру
    def check_availability(name, start, end):

        for booking in reservations:

            if booking["car"] == name:

                if start < booking["end"] and end > booking["start"]:
                    return False

        return True

    # Құнын есептеу
    def calculate():

        try:
            name, start, end, hours = get_booking_data()

            if not check_availability(name, start, end):
                result_label.config(
                    text="Бұл уақытта автокөлік бос емес!"
                )
                messagebox.showwarning(
                    "Брондау",
                    "Бұл автокөлік көрсетілген уақытта бос емес!"
                )
                return

            total = prices[name] * hours

            result_label.config(
                text=f"Жалпы төлем: {total:,} тг"
            )

        except ValueError as error:
            messagebox.showerror("Қате", str(error))

    # Брондаулар тізімін жаңарту
    booking_list = tk.Listbox(
        root,
        width=83,
        height=7,
        font=("Arial", 9)
    )

    def refresh_reservations():

        booking_list.delete(0, tk.END)

        for booking in reservations:

            booking_list.insert(
                tk.END,
                f"{booking['car']} | "
                f"{booking['start'].strftime('%Y-%m-%d %H:%M')} - "
                f"{booking['end'].strftime('%Y-%m-%d %H:%M')} | "
                f"{booking['hours']} сағат | "
                f"{booking['total']:,} тг | Төленді"
            )

    # Төлем жасау және брондау
    def make_payment():

        try:
            name, start, end, hours = get_booking_data()

            if not check_availability(name, start, end):
                messagebox.showwarning(
                    "Брондау",
                    "Бұл автокөлік көрсетілген уақытта бос емес!"
                )
                return

            total = prices[name] * hours

            answer = messagebox.askyesno(
                "Төлем жасау",
                f"Автокөлік: {name}\n"
                f"Басталу уақыты: {start.strftime('%Y-%m-%d %H:%M')}\n"
                f"Аяқталу уақыты: {end.strftime('%Y-%m-%d %H:%M')}\n"
                f"Жалдау ұзақтығы: {hours} сағат\n\n"
                f"Жалпы төлем: {total:,} тг\n\n"
                "Төлемді растайсыз ба?"
            )

            if not answer:
                return

            reservations.append({
                "car": name,
                "start": start,
                "end": end,
                "hours": hours,
                "total": total
            })

            refresh_reservations()

            result_label.config(
                text=f"Төленді: {total:,} тг"
            )

            messagebox.showinfo(
                "Төлем",
                "Төлем сәтті орындалды!\n"
                "Автокөлік сәтті брондалды."
            )

        except ValueError as error:
            messagebox.showerror("Қате", str(error))

    # Батырмалар
    tk.Button(
        root,
        text="Құнын есептеу",
        font=("Arial", 11),
        width=22,
        command=calculate
    ).pack(pady=5)

    tk.Button(
        root,
        text="ТӨЛЕМ ЖАСАУ",
        font=("Arial", 11, "bold"),
        width=22,
        bg="#159c8a",
        fg="white",
        activebackground="#117b70",
        command=make_payment
    ).pack(pady=8)

    # Брондалған автокөліктер
    tk.Label(
        root,
        text="Брондалған автокөліктер",
        font=("Arial", 13, "bold"),
        bg="#eef2f5"
    ).pack(pady=(12, 5))

    booking_list.pack(padx=20, pady=5)

    root.mainloop()


# Бағдарламаны іске қосу
if __name__ == "__main__":
    open_application()
