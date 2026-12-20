# Билет 17. Аэропорт «Восток»


class Baggage:
    title = "Багаж"
    max_weight = 0
    fee = 0
    extra = ""

    def __init__(self, owner, weight):
        self.owner = owner
        self._weight = 0
        self.weight = weight

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if (
            not isinstance(value, (int, float))
            or isinstance(value, bool)
            or value < 0.1
            or value > 100
        ):
            raise ValueError("Вес багажа должен быть в пределах 0,1–100 кг")
        self._weight = value

    def allowed(self):
        return self.weight <= self.max_weight

    def tag(self):
        status = "допущено к провозу" if self.allowed() else "не допущено (превышение веса)"
        line = (
            f"{self.title} — {self.owner}, вес {self.weight} кг, сбор {self.fee} руб., {status}"
        )
        if self.extra:
            line += f", {self.extra}"
        return line


class HandLuggage(Baggage):
    title = "Ручная кладь"
    max_weight = 8
    fee = 0


class Suitcase(Baggage):
    title = "Чемодан"
    max_weight = 23
    fee = 500
    extra = "со страховкой"


class Oversized(Baggage):
    title = "Негабарит (спортивное снаряжение)"
    max_weight = 100
    fee = 1500
    extra = "отдельный отсек"


def main():
    items = [
        HandLuggage("Иванов", 6),
        HandLuggage("Петрова", 9.5),
        Suitcase("Сидоров", 18),
        Suitcase("Кузнецов", 25),
        Oversized("Смирнов", 32),
    ]
    items[2].weight = 20

    print("Талоны багажа:")
    for item in items:
        print(" ", item.tag())

    allowed = [item for item in items if item.allowed()]
    print(f"\nДопущено к провозу ({len(allowed)}):")
    for item in allowed:
        print(f"  {item.owner} — {item.title}, {item.weight} кг")
    print(f"Суммарный сбор: {sum(item.fee for item in allowed)} руб.")

    print("\nПроверка ограничений:")
    for bad in [0.05, 120]:
        try:
            items[0].weight = bad
        except ValueError as e:
            print("Ошибка:", e)


if __name__ == "__main__":
    main()
