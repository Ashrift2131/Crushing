# Билет 7. Сервис «КиноРек»


class Movie:
    genre = "фильм"

    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    @property
    def rating(self):
        return self._rating

    @rating.setter
    def rating(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value < 1 or value > 10:
            raise ValueError("Рейтинг должен быть от 1 до 10")
        self._rating = value

    def recommendation(self):
        raise NotImplementedError

    def card(self):
        return (
            f"{self.title} ({self.year}), {self.genre}, рейтинг {self.rating} — "
            f"рекомендация: «{self.recommendation()}»"
        )


class Comedy(Movie):
    genre = "комедия"

    def recommendation(self):
        return "для лёгкого вечера"


class Thriller(Movie):
    genre = "триллер"

    def recommendation(self):
        return "не смотреть ночью"


class Documentary(Movie):
    genre = "документальный"

    def recommendation(self):
        return "для расширения кругозора"


def main():
    catalog = [
        Comedy("Джентльмены удачи", 1971, 8.9),
        Comedy("Один дома", 1990, 8.3),
        Thriller("Молчание ягнят", 1991, 8.6),
        Thriller("Семь", 1995, 7.9),
        Documentary("Планета Земля", 2006, 9.4),
        Documentary("Океаны", 2009, 8.2),
    ]

    print("Каталог фильмов:")
    for movie in catalog:
        print(" ", movie.card())

    print("\nПо убыванию рейтинга:")
    for movie in sorted(catalog, key=lambda m: m.rating, reverse=True):
        print(f"  {movie.title} — {movie.rating}")

    best = [movie for movie in catalog if movie.rating >= 8]
    print(f"\nФильмы с рейтингом не ниже 8 ({len(best)}):")
    for movie in best:
        print(f"  {movie.title} ({movie.year}) — {movie.rating}")

    print("\nПроверка ограничений:")
    try:
        Comedy("Неудачный фильм", 2024, 11)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
