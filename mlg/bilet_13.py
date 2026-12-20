# Билет 13. Цех «Дерево-Дом»


class Product:
    title = "Изделие"
    film_layers = 0
    boxes = 0

    def __init__(self, name, material, length, width, height):
        self.name = name
        self.material = material
        self.length = length
        self.width = width
        self.height = height

    @staticmethod
    def _check_size(value, side):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError(f"Размер ({side}) должен быть положительным числом")

    @property
    def length(self):
        return self._length

    @length.setter
    def length(self, value):
        self._check_size(value, "длина")
        self._length = value

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._check_size(value, "ширина")
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._check_size(value, "высота")
        self._height = value

    @property
    def volume(self):
        return round(self.length * self.width * self.height, 3)

    @property
    def delivery_price(self):
        return 800 if self.volume > 1 else 500

    def packaging(self):
        raise NotImplementedError

    def card(self):
        return (
            f"{self.title} «{self.name}» ({self.material}): {self.length}×{self.width}×{self.height} м, "
            f"объём {self.volume:.3f} м³, упаковка — {self.packaging()}, доставка {self.delivery_price} руб."
        )


class Table(Product):
    title = "Стол"
    film_layers = 2

    def packaging(self):
        return f"{self.film_layers} слоя плёнки"


class Chair(Product):
    title = "Стул"
    film_layers = 1

    def packaging(self):
        return f"{self.film_layers} слой плёнки"


class Shelf(Product):
    title = "Полка"
    boxes = 1

    def packaging(self):
        return f"{self.boxes} коробка"


def main():
    batch = [
        Table("Обеденный", "дуб", 1.6, 0.9, 0.75),
        Table("Журнальный", "сосна", 1.2, 0.8, 0.75),
        Chair("Венский", "бук", 0.5, 0.5, 1.0),
        Chair("Классика", "дуб", 0.45, 0.45, 0.9),
        Shelf("Настенная", "сосна", 1.2, 0.3, 0.9),
        Shelf("Стеллаж", "дуб", 2.0, 0.4, 1.5),
    ]

    print("Карточки доставки:")
    for product in batch:
        print(" ", product.card())

    big = [p for p in batch if p.volume > 1]
    print("\nКрупногабаритные (объём свыше 1 м³):")
    for product in big:
        print(f"  {product.title} «{product.name}» — {product.volume:.3f} м³")

    film = sum(p.film_layers for p in batch)
    boxes = sum(p.boxes for p in batch)
    print(f"\nСуммарный расход упаковки: плёнка — {film} слоёв, коробки — {boxes} шт.")

    print("\nПроверка ограничений:")
    try:
        Chair("Хрупкий", "берёза", -0.5, 0.5, 0.9)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
