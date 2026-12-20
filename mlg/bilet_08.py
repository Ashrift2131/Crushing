# Билет 8. Клуб «Атлет»


class Membership:
    title = "Абонемент"

    def __init__(self, owner, base_price, visits):
        self.owner = owner
        self.base_price = base_price
        self.visits = visits
        self._trainer = False

    @property
    def trainer(self):
        return self._trainer

    @property
    def price(self):
        if self._trainer:
            return round(self.base_price * 1.15, 2)
        return self.base_price

    @property
    def price_per_visit(self):
        return round(self.price / self.visits, 2)

    def add_trainer(self):
        if self._trainer:
            raise ValueError("Персональный тренер уже подключён")
        self._trainer = True

    def conditions(self):
        return "без дополнительных условий"

    def summary(self):
        trainer = "с персональным тренером" if self._trainer else "без тренера"
        return (
            f"{self.owner}: {self.title}, лимит {self.visits} посещений, "
            f"цена {self.price:.2f} руб. ({trainer}; {self.conditions()})"
        )


class DailyMembership(Membership):
    title = "Дневной абонемент"

    def __init__(self, owner, base_price=4000):
        super().__init__(owner, base_price, 12)

    def conditions(self):
        return "визиты с 9 до 17"


class FullMembership(Membership):
    title = "Полный абонемент"

    def __init__(self, owner, base_price=7500):
        super().__init__(owner, base_price, 30)

    def conditions(self):
        return "посещения в любое время"


class FamilyMembership(Membership):
    title = "Семейный абонемент"

    def __init__(self, owner, base_price=11000):
        super().__init__(owner, base_price, 40)

    def conditions(self):
        return "два посетителя"


def main():
    memberships = [
        DailyMembership("Иван Петров"),
        FullMembership("Мария Соколова"),
        FamilyMembership("Семья Кузнецовых"),
        DailyMembership("Алексей Смирнов"),
        FullMembership("Ольга Морозова"),
    ]
    memberships[0].add_trainer()
    memberships[1].add_trainer()
    memberships[2].add_trainer()

    print("Абонементы клуба:")
    for membership in memberships:
        print(" ", membership.summary())

    best = min(memberships, key=lambda m: m.price_per_visit)
    print(
        f"\nСамый выгодный по цене за визит: {best.owner} — "
        f"{best.price_per_visit:.2f} руб. за визит"
    )
    print(f"Суммарный лимит посещений: {sum(m.visits for m in memberships)}")

    print("\nПроверка ограничений:")
    try:
        memberships[1].add_trainer()
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
