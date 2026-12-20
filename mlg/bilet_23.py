# Билет 23. Мастерская «Стежок»


class Order:
    title = "Изделие"
    fittings = 0
    hours = 0
    base_price = 0
    sizes = ("XS", "S", "M", "L", "XL", "XXL")

    def __init__(self, fabric, size):
        self.fabric = fabric
        self.size = size
        self._urgent = False

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value not in self.sizes:
            raise ValueError("Размер должен быть одним из: " + ", ".join(self.sizes))
        self._size = value

    @property
    def urgent(self):
        return self._urgent

    def make_urgent(self):
        if self._urgent:
            raise ValueError(f"Заказ «{self.title}» уже срочный")
        self._urgent = True

    @property
    def price(self):
        return self.base_price * (2 if self._urgent else 1)

    def card(self):
        status = "срочный (цена ×2)" if self._urgent else "обычный"
        return (
            f"{self.title}: ткань — {self.fabric}, размер {self.size}, примерок — {self.fittings}, "
            f"трудоёмкость {self.hours} ч, цена {self.price} руб., заказ {status}"
        )


class Dress(Order):
    title = "Платье"
    fittings = 2
    hours = 20
    base_price = 6000


class Coat(Order):
    title = "Пальто"
    fittings = 3
    hours = 40
    base_price = 14000


class Shirt(Order):
    title = "Рубашка"
    fittings = 0
    hours = 8
    base_price = 2500


def main():
    orders = [
        Dress("шёлк", "M"),
        Coat("шерсть", "XL"),
        Shirt("хлопок", "S"),
        Dress("лён", "XS"),
        Coat("твид", "L"),
    ]
    orders[0].make_urgent()
    orders[4].make_urgent()

    print("Заказ-карточки:")
    for order in orders:
        print(" ", order.card())

    print("\nПо трудоёмкости:")
    for order in sorted(orders, key=lambda o: o.hours):
        print(f"  {order.title} ({order.fabric}, {order.size}) — {order.hours} ч")

    print(f"\nСуммарные часы работы: {sum(o.hours for o in orders)} ч")

    print("\nПроверка ограничений:")
    try:
        orders[0].make_urgent()
    except ValueError as e:
        print("Ошибка:", e)
    try:
        Dress("хлопок", "XXXL")
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
