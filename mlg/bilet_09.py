# Билет 9. Планетарий «Заря»


class SpaceObject:
    kind = "Объект"

    def __init__(self, name, size):
        self.name = name
        self.size = size

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if (
            not isinstance(value, (int, float))
            or isinstance(value, bool)
            or value < 0
            or value > 2
        ):
            raise ValueError("Видимый угловой размер должен быть в пределах 0–2 градусов")
        self._size = value

    @property
    def visible(self):
        return self.size >= 0.1

    def feature(self):
        raise NotImplementedError

    def note(self):
        status = "заметен невооружённым глазом" if self.visible else "не виден глазу"
        return (
            f"{self.name} ({self.kind}), {self.feature()}, "
            f"угловой размер {self.size}° — {status}"
        )


class Moon(SpaceObject):
    kind = "спутник Земли"

    def __init__(self, phase, size):
        super().__init__("Луна", size)
        self.phase = phase

    def feature(self):
        return f"фаза — {self.phase}"


class Mars(SpaceObject):
    kind = "планета"

    def __init__(self, distance, size):
        super().__init__("Марс", size)
        self.distance = distance

    def feature(self):
        return f"расстояние до Земли — {self.distance} а.е."


class Nebula(SpaceObject):
    kind = "туманность"

    def __init__(self, name, magnitude, size):
        super().__init__(name, size)
        self.magnitude = magnitude

    def feature(self):
        return f"звёздная величина {self.magnitude}"


def main():
    objects = [
        Moon("полнолуние", 0.52),
        Mars(0.55, 0.02),
        Nebula("Туманность Ориона", 4.0, 1.1),
    ]

    print("Вечернее шоу:")
    for obj in objects:
        print(" ", obj.note())

    print("\nПо угловому размеру:")
    for obj in sorted(objects, key=lambda o: o.size):
        print(f"  {obj.name} — {obj.size}°")

    big = [obj for obj in objects if obj.visible]
    print("\nОбъекты крупнее 0,1°:", ", ".join(obj.name for obj in big))

    print("\nПроверка ограничений:")
    try:
        Moon("новолуние", 2.5)
    except ValueError as e:
        print("Ошибка:", e)


if __name__ == "__main__":
    main()
