# Билет 24. Библиотека «Э-Книга»


class Reader:
    kind = "Читатель"
    limit = 0
    days = 0

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self._taken = []

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not isinstance(value, str) or "@" not in value:
            raise ValueError("Электронная почта должна содержать символ «@»")
        self._email = value

    @property
    def taken(self):
        return list(self._taken)

    @property
    def limit_text(self):
        return "без лимита" if self.limit is None else str(self.limit)

    def borrow(self, book):
        if self.limit is not None and len(self._taken) >= self.limit:
            raise ValueError(f"{self.name}: превышен лимит — не более {self.limit} книг")
        self._taken.append(book)
        if self.limit is None:
            taken_info = f"на руках {len(self._taken)}"
        else:
            taken_info = f"на руках {len(self._taken)} из {self.limit}"
        return (
            f"{self.name} ({self.kind}): выдана книга «{book}», срок {self.days} дн., "
            f"{taken_info}"
        )

    def summary(self):
        return (
            f"{self.name} ({self.kind}): лимит книг — {self.limit_text}, "
            f"срок выдачи — {self.days} дн., e-mail: {self.email}"
        )


class FreeReader(Reader):
    kind = "Бесплатный читатель"
    limit = 2
    days = 14


class Subscriber(Reader):
    kind = "Подписчик"
    limit = 10
    days = 30


class CorporateReader(Reader):
    kind = "Корпоративный читатель"
    limit = None
    days = 90


def main():
    readers = [
        FreeReader("Анна Смирнова", "anna.smirnova@mail.ru"),
        FreeReader("Иван Волков", "ivan.volkov@mail.ru"),
        Subscriber("Мария Орлова", "maria.orlova@yandex.ru"),
        CorporateReader("ООО «Вектор»", "library@vektor.ru"),
    ]
    books = ["Мастер и Маргарита", "Преступление и наказание", "Война и мир", "Тихий Дон"]

    print("Выдача книг:")
    for reader, book in zip(readers, books):
        print(" ", reader.summary())
        print("   ", reader.borrow(book))

    top = max(
        readers,
        key=lambda r: r.limit if r.limit is not None else float("inf"),
    )
    top_limit = "без лимита" if top.limit is None else f"{top.limit} книг"
    print(f"\nЧитатель с максимальным лимитом: {top.name} — {top_limit}")

    first = readers[0]
    print("\nПроверка лимита бесплатного читателя:")
    print(" ", first.borrow("Евгений Онегин"))
    try:
        first.borrow("Герой нашего времени")
    except ValueError as e:
        print("Ошибка:", e)

    print("\nПроверка ограничений:")
    try:
        FreeReader("Тест", "test.mail.ru")
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
