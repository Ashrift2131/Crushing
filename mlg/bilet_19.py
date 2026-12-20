# Билет 19. Агентство «Гарант-Полис»


class Policy:
    title = "Полис"

    def __init__(self, client, coverage):
        self.client = client
        self.coverage = coverage
        self._events = 0
        self._closed = False

    @property
    def premium(self):
        raise NotImplementedError

    @property
    def events(self):
        return self._events

    @property
    def closed(self):
        return self._closed

    def register_event(self):
        if self._closed:
            raise ValueError(
                f"Полис {self.title.lower()} клиента {self.client} закрыт — "
                f"страховые случаи не принимаются"
            )
        self._events += 1
        if self._events == 3:
            self._closed = True
        line = (
            f"{self.title} ({self.client}): случай №{self._events}, "
            f"премия {self.premium:.2f} руб."
        )
        if self._closed:
            line += " — полис расторгнут"
        return line


class HousingPolicy(Policy):
    title = "Жильё"

    @property
    def premium(self):
        return self.coverage * 0.004


class CascoPolicy(Policy):
    title = "Автокаско"

    @property
    def premium(self):
        return self.coverage * 0.05


class HealthPolicy(Policy):
    title = "Здоровье"
    fixed = 5000

    @property
    def premium(self):
        return self.fixed + self.coverage * 0.01


def main():
    portfolio = [
        HousingPolicy("Иванов", 2_000_000),
        CascoPolicy("Петров", 800_000),
        HealthPolicy("Сидорова", 500_000),
        HousingPolicy("Кузнецов", 3_500_000),
        CascoPolicy("Смирнов", 1_200_000),
        HealthPolicy("Волкова", 300_000),
    ]

    print("Регистрация страховых случаев:")
    for policy in portfolio:
        print(" ", policy.register_event())

    print(f"\nСуммарная премия портфеля: {sum(p.premium for p in portfolio):.2f} руб.")

    housing = portfolio[0]
    print("\nДоведём полис «Жильё» (Иванов) до расторжения:")
    for _ in range(2):
        print(" ", housing.register_event())

    print("\nПроверка ограничений:")
    try:
        housing.register_event()
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
