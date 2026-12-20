# Билет 2. Парк «Юполун»


class Ticket:
    attraction = "Аттракцион"
    duration = 0

    def __init__(self, code, age):
        self.code = code
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError("Возраст должен быть целым числом")
        if value < 0:
            raise ValueError("Возраст не может быть отрицательным")
        self._age = value

    def allowed(self):
        raise NotImplementedError

    def summary(self):
        status = "допуск есть" if self.allowed() else "допуска нет"
        return (
            f"Билет №{self.code} — {self.attraction}, возраст {self.age} лет: "
            f"{status}, катание {self.duration} мин"
        )


class CarouselTicket(Ticket):
    attraction = "Карусель"
    duration = 5

    def allowed(self):
        return self.age >= 4


class CoasterTicket(Ticket):
    attraction = "Американские горки"
    duration = 3

    def __init__(self, code, age, height):
        super().__init__(code, age)
        self.height = height

    def allowed(self):
        return self.age >= 12 and self.height >= 140


class HorrorRoomTicket(Ticket):
    attraction = "Комната страха"
    duration = 15

    def allowed(self):
        return self.age >= 16


def main():
    tickets = [
        CarouselTicket(101, 6),
        CoasterTicket(102, 14, 152),
        HorrorRoomTicket(103, 15),
        CoasterTicket(104, 11, 146),
        HorrorRoomTicket(105, 17),
        CarouselTicket(106, 3),
    ]

    print("Проданные билеты:")
    for ticket in tickets:
        print(" ", ticket.summary())

    allowed = [ticket for ticket in tickets if ticket.allowed()]
    print(f"\nДопущено к катанию: {len(allowed)}")
    for ticket in allowed:
        print(f"  №{ticket.code} — {ticket.attraction} ({ticket.age} лет)")

    print("\nПроверка ограничений:")
    try:
        CarouselTicket(107, -2)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
