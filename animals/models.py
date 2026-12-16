# Рисунок 1 — классы животных (1 базовый + 2 наследника)

class Animal:
    """Базовый класс: у любого животного есть название и место обитания."""

    def __init__(self, name, habitat):
        self.name = name
        self.habitat = habitat

    def get_name(self):
        return self.name

    def get_habitat(self):
        return self.habitat


class Mammal(Animal):
    """Млекопитающее: добавляется цвет шерсти."""

    def __init__(self, name, habitat, fur_color):
        super().__init__(name, habitat)
        self.fur_color = fur_color

    def get_fur_color(self):
        return self.fur_color


class Bird(Animal):
    """Птица: добавляется размах крыльев (в сантиметрах)."""

    def __init__(self, name, habitat, wingspan):
        super().__init__(name, habitat)
        self.wingspan = wingspan

    def get_wingspan(self):
        return self.wingspan


# Рисунок 2 — «база данных» в оперативной памяти (списки)

MAMMALS = [
    Mammal('Лев', 'Африка, саванны', 'Рыжевато-жёлтый'),
    Mammal('Бурый медведь', 'Леса Евразии и Северной Америки', 'Коричневый'),
    Mammal('Волк', 'Евразия, Северная Америка', 'Серый'),
]

BIRDS = [
    Bird('Беркут', 'Горы и степи Евразии', 210),
    Bird('Воробей', 'Города и сёла Евразии', 21),
    Bird('Странствующий альбатрос', 'Южные океаны', 300),
]
