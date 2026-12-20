# Билет 27. Пиццерия «Помодоро»


class Pizza:
    dough = "тесто"
    bake_time = 0
    size_prices = {25: 300, 30: 400, 35: 500}
    size_calories = {25: 600, 30: 800, 35: 1000}
    max_toppings = 7

    def __init__(self, size):
        if size not in self.size_prices:
            raise ValueError("Размер пиццы должен быть 25, 30 или 35 см")
        self.size = size
        self._toppings = []

    @property
    def toppings(self):
        return list(self._toppings)

    def add_topping(self, name, price, calories):
        if any(t[0].lower() == name.lower() for t in self._toppings):
            raise ValueError(f"Начинка «{name}» уже добавлена")
        if len(self._toppings) >= self.max_toppings:
            raise ValueError(f"Нельзя добавить больше {self.max_toppings} начинок")
        self._toppings.append((name, price, calories))

    @property
    def price(self):
        return self.size_prices[self.size] + sum(t[1] for t in self._toppings)

    @property
    def calories(self):
        return self.size_calories[self.size] + sum(t[2] for t in self._toppings)

    def receipt(self):
        if self._toppings:
            toppings = ", ".join(
                f"{name} (+{price} руб., +{cal} ккал)"
                for name, price, cal in self._toppings
            )
        else:
            toppings = "без начинки"
        return (
            f"Пицца {self.size} см, {self.dough} тесто, выпечка {self.bake_time} мин: "
            f"{toppings}; цена {self.price} руб., калорийность {self.calories} ккал"
        )


class ThinPizza(Pizza):
    dough = "тонкое"
    bake_time = 8


class ThickPizza(Pizza):
    dough = "толстое"
    bake_time = 14


def main():
    pizzas = [
        ThinPizza(30),
        ThickPizza(35),
        ThinPizza(25),
        ThickPizza(30),
        ThinPizza(35),
    ]

    pizzas[0].add_topping("Пепперони", 120, 250)
    pizzas[0].add_topping("Сыр моцарелла", 100, 180)

    pizzas[1].add_topping("Бекон", 130, 300)
    pizzas[1].add_topping("Грибы", 80, 40)
    pizzas[1].add_topping("Томаты", 60, 30)
    pizzas[1].add_topping("Оливки", 70, 60)

    pizzas[2].add_topping("Сыр моцарелла", 100, 180)
    pizzas[2].add_topping("Томаты", 60, 30)

    for name, price, calories in [
        ("Пепперони", 120, 250),
        ("Бекон", 130, 300),
        ("Грибы", 80, 40),
        ("Оливки", 70, 60),
        ("Томаты", 60, 30),
        ("Лук", 40, 25),
        ("Перец", 50, 20),
    ]:
        pizzas[3].add_topping(name, price, calories)

    pizzas[4].add_topping("Бекон", 130, 300)
    pizzas[4].add_topping("Оливки", 70, 60)
    pizzas[4].add_topping("Томаты", 60, 30)

    print("Чеки заказа:")
    for pizza in pizzas:
        print(" ", pizza.receipt())

    print("\nПо калорийности:")
    for pizza in sorted(pizzas, key=lambda p: p.calories):
        print(
            f"  {pizza.size} см, {pizza.dough} тесто — {pizza.calories} ккал, "
            f"{pizza.price} руб."
        )

    expensive = max(pizzas, key=lambda p: p.price)
    print(
        f"\nСамая дорогая пицца: {expensive.size} см на {expensive.dough} тесте — "
        f"{expensive.price} руб."
    )

    print("\nПроверка ограничений:")
    try:
        pizzas[0].add_topping("Пепперони", 120, 250)
    except ValueError as e:
        print("Ошибка:", e)
    try:
        pizzas[3].add_topping("Бананы", 90, 80)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
