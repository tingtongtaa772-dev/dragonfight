import random


class Hero:
    def __init__(self, name: str, hp: int, attack: int):
        self.name = name
        self.hp = hp
        self.attack = attack

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, damage: int) -> None:
        self.hp = max(0, self.hp - damage)


class Enemy:
    def __init__(self, name: str, hp: int, attack: int):
        self.name = name
        self.hp = hp
        self.attack = attack

    def is_alive(self) -> bool:
        return self.hp > 0

    def take_damage(self, damage: int) -> None:
        self.hp = max(0, self.hp - damage)


# Список із трьома ворогами для арени (перевірені збалансовані цифри)
ENEMY_DATA = [
    {"name": "Лісовий Гоблін", "hp": 45, "attack": 8},
    {"name": "Скелет-Воїн", "hp": 70, "attack": 12},
    {"name": "Темний Лицар", "hp": 110, "attack": 18},
]


def fight(hero: Hero, enemy: Enemy) -> bool:
    """Проводить покроковий бій між героєм і ворогом у циклі while.
    Повертає True, якщо герой переміг, і False, якщо загинув.
    """
    print(f"\n⚔️ Починається бій: {hero.name} (HP: {hero.hp}) vs {enemy.name} (HP: {enemy.hp})")

    while hero.is_alive() and enemy.is_alive():
        # Хід героя
        hero_dmg = random.randint(hero.attack - 3, hero.attack + 3)
        enemy.take_damage(hero_dmg)
        print(f"  -> {hero.name} завдає {hero_dmg} шкоди. У {enemy.name} залишилось {enemy.hp} HP.")

        if not enemy.is_alive():
            print(f"✅ Ворог {enemy.name} переможений!")
            return True

        # Хід ворога
        enemy_dmg = random.randint(max(1, enemy.attack - 2), enemy.attack + 2)
        hero.take_damage(enemy_dmg)
        print(f"  <- {enemy.name} атакує на {enemy_dmg} шкоди. У {hero.name} залишилось {hero.hp} HP.")

    return False


def main():
    hero = Hero(name="Арагорн", hp=150, attack=20)
    defeated_count = 0

    print(f"=== АРЕНА ВІДКРИТА! Герой: {hero.name} (HP: {hero.hp}, Атака: {hero.attack}) ===")

    # Проходимо по списку ворогів
    for data in ENEMY_DATA:
        enemy = Enemy(**data)
        won = fight(hero, enemy)

        if won:
            defeated_count += 1
        else:
            print(f"\n💀 ПОРАЗКА! {hero.name} загинув у бою проти {enemy.name}.")
            break

    print("\n=== ПІДСУМОК АРЕНИ ===")
    print(f"Переможено ворогів: {defeated_count} із {len(ENEMY_DATA)}")
    if defeated_count == len(ENEMY_DATA):
        print(f"🏆 Вітаємо! {hero.name} пройшов усю арену!")


if __name__ == "__main__":
    main()
