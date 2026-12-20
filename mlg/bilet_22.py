# Билет 22. Театр «Арена»


class Ticket:
    kind = "Билет"
    factor = 1.0

    def __init__(self, row, seat, base_price):
        self.row = row
        self.seat = seat
        self.base_price = base_price

    @property
    def row(self):
        return self._row

    @row.setter
    def row(self, value):
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            or value > 20
        ):
            raise ValueError("Ряд должен быть целым числом от 1 до 20")
        self._row = value

    @property
    def seat(self):
        return self._seat

    @seat.setter
    def seat(self, value):
        if (
            not isinstance(value, int)
            or isinstance(value, bool)
            or value < 1
            or value > 40
        ):
            raise ValueError("Место должно быть целым числом от 1 до 40")
        self._seat = value

    @property
    def price(self):
        return round(self.base_price * self.factor, 2)

    def move(self, new_row, new_seat):
        self.row = new_row
        self.seat = new_seat

    def control(self):
        return (
            f"Ряд {self.row}, место {self.seat} | {self.kind} | "
            f"к оплате {self.price:.2f} руб."
        )


class PremiereTicket(Ticket):
    kind = "Премьера"
    factor = 1.5


class RegularTicket(Ticket):
    kind = "Основной репертуар"
    factor = 1.0


class ChildrenTicket(Ticket):
    kind = "Детский утренник"
    factor = 0.6


def main():
    tickets = [
        PremiereTicket(3, 12, 3000),
        PremiereTicket(4, 7, 3000),
        RegularTicket(8, 15, 2000),
        RegularTicket(10, 22, 2000),
        ChildrenTicket(2, 5, 1200),
        ChildrenTicket(2, 6, 1200),
    ]
    tickets[2].move(9, 14)

    print("Контрольные строки на входе:")
    for ticket in tickets:
        print(" ", ticket.control())

    print(f"\nВыручка кассы: {sum(t.price for t in tickets):.2f} руб.")
    expensive = max(tickets, key=lambda t: t.price)
    print(
        f"Самый дорогой билет: ряд {expensive.row}, место {expensive.seat} — "
        f"{expensive.price:.2f} руб. ({expensive.kind})"
    )

    print("\nПроверка ограничений:")
    for row, seat in [(21, 5), (5, 41)]:
        try:
            tickets[0].move(row, seat)
        except ValueError as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
