# Билет 1. Кофейня «Кофе-Пойнт»


class Drink:
    def __init__(self, name, price):
        self.name = name
        if price <= 0:
            raise ValueError("Цена напитка должна быть положительной")
        self.__price = price
        self._syrup = 0

    @property
    def price(self):
        return self.__price

    def add_syrup(self, percent):
        if percent <= 0:
            raise ValueError("Процент сиропа должен быть больше нуля")
        self._syrup = percent
        self.__price = round(self.__price * (1 + percent / 100), 2)

    def cooking(self):
        raise NotImplementedError

    def card(self):
        syrup = f", сироп +{self._syrup}%" if self._syrup else ""
        return f"{self.name}: {self.price:.2f} руб., способ приготовления — {self.cooking()}{syrup}"


class Espresso(Drink):
    def cooking(self):
        return "пролив 30 с"


class Latte(Drink):
    def cooking(self):
        return "эспрессо 30 с + взбивание молока, всего 90 с"


class ColdCocktail(Drink):
    def cooking(self):
        return "лёд и шейкер, 120 с"


def main():
    order = [
        Espresso("Эспрессо", 120),
        Latte("Латте", 190),
        ColdCocktail("Холодный коктейль", 240),
    ]
    order[1].add_syrup(20)

    print("Заказ:")
    for drink in order:
        print(" ", drink.card())
    print(f"Итоговая стоимость: {sum(drink.price for drink in order):.2f} руб.")

    print("\nПроверка ограничений:")
    try:
        order[0].add_syrup(0)
    except ValueError as e:
        print("Ошибка:", e)

    try:
        order[0].price = 1
    except AttributeError:
        print("Цену напитка нельзя изменить напрямую (свойство только для чтения)")


if __name__ == "__main__":
    main()
