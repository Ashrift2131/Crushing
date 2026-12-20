# Билет 26. Мастерская «Самоцвет»


class Jewelry:
    title = "Украшение"
    complexity = 1.0

    def __init__(self, name, weight):
        self.name = name
        self.weight = weight
        self._polish_count = 0

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("Вес изделия должен быть положительным числом")
        self._weight = value

    @property
    def polish_count(self):
        return self._polish_count

    def polish(self):
        if self._polish_count >= 10:
            raise ValueError(
                f"Изделие «{self.name}» уже отполировано 10 раз — лимит исчерпан"
            )
        self._polish_count += 1
        self.weight = round(self.weight * 0.98, 3)

    def price(self, rate):
        return round(self.weight * rate * self.complexity, 2)

    def certificate(self, rate):
        return (
            f"{self.title} «{self.name}»: вес {self.weight} г, "
            f"коэффициент сложности {self.complexity}, курс {rate} руб./г, "
            f"цена {self.price(rate):.2f} руб."
        )


class Ring(Jewelry):
    title = "Кольцо"
    complexity = 1.2


class Chain(Jewelry):
    title = "Цепочка"
    complexity = 1.5


class Earrings(Jewelry):
    title = "Серьги"
    complexity = 1.1


def main():
    rate = 6500
    items = [
        Ring("Аврора", 4.5),
        Ring("Волна", 3.2),
        Chain("Ривьера", 8.0),
        Chain("Грация", 6.4),
        Earrings("Капля", 2.8),
        Earrings("Созвездие", 3.5),
    ]

    for _ in range(10):
        items[0].polish()
    print(f"Кольцо «Аврора» после 10 полировок: {items[0].weight} г")
    try:
        items[0].polish()
    except ValueError as e:
        print("Ошибка:", e)

    print("\nВитрина (курс 6500 руб./г):")
    for item in items:
        print(" ", item.certificate(rate))

    print(f"\nСтоимость всей витрины: {sum(item.price(rate) for item in items):.2f} руб.")
    expensive = max(items, key=lambda item: item.price(rate))
    print(
        f"Самое дорогое изделие: {expensive.title} «{expensive.name}» — "
        f"{expensive.price(rate):.2f} руб."
    )

    print("\nПроверка ограничений:")
    try:
        items[1].weight = -1
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
