# Билет 4. Пекарня «Тёплый хлеб»


class Product:
    title = "Изделие"
    markup = 0

    def __init__(self, name, bake_time, cost):
        self.name = name
        self.bake_time = bake_time
        self.cost = cost

    def price(self, discount=0):
        if discount < 0 or discount > 50:
            raise ValueError("Скидка должна быть в пределах 0–50 %")
        return round(self.cost * (1 + self.markup / 100) * (1 - discount / 100), 2)

    def card(self, discount=0):
        return (
            f"{self.title} «{self.name}»: выпечка {self.bake_time} мин, "
            f"себестоимость {self.cost:.2f} руб., цена {self.price(discount):.2f} руб."
        )


class Bun(Product):
    title = "Булка"
    markup = 30


class Cake(Product):
    title = "Торт"
    markup = 80


class Bread(Product):
    title = "Хлеб"
    markup = 10


def main():
    products = [
        Bun("Городская", 20, 25),
        Bun("Сдобная", 25, 35),
        Cake("Наполеон", 90, 450),
        Cake("Медовик", 75, 380),
        Bread("Бородинский", 60, 40),
        Bread("Белый", 45, 32),
    ]

    print("Витрина пекарни:")
    for product in products:
        print(" ", product.card())

    best = max(products, key=lambda p: p.price())
    print(f"\nСамое дорогое изделие: {best.title} «{best.name}» — {best.price():.2f} руб.")
    print(f"Суммарная выручка: {sum(p.price() for p in products):.2f} руб.")
    first = products[0]
    print(f"Цена булки «{first.name}» со скидкой 10 %: {first.price(10):.2f} руб.")

    print("\nПроверка ограничений:")
    try:
        products[0].price(60)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
