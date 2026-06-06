from model.creature import Creature

_creatures = [
    Creature(name='Shanel',
             aka='Lev',
             country='RU',
             area='Leningrad',
             description='Orange'
             ),
    Creature(name='Silone',
             aka='sisilone',
             country='EN',
             area='London',
             description='mfkr')
]


def get_all() -> list[Creature]:
    return _creatures


def get_one(name: str) -> Creature:
    for _creature in _creatures:
        if _creature.name == name:
            return _creature


def create(creature: Creature) -> Creature:
    return creature


def update(creature: Creature) -> Creature:
    return creature


def replace(creature: Creature) -> Creature:
    return creature


def delete(name: str) -> bool:
    return True
