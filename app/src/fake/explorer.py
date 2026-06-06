from model.explorer import Explorer


_explorers = [
    Explorer(name='Timofei Ipatov',
             country='RU',
             description='Simracer'),
    Explorer(name='Pavel Durov',
             country='AE',
             description='Freedom')
]


def get_all() -> list[Explorer]:
    return _explorers


def get_one(name: str) -> Explorer | None:
    for _explorer in _explorers:
        if _explorer.name == name:
            return _explorer

    return None


def create(explorer: Explorer) -> Explorer:
    return explorer


def update(explorer: Explorer) -> Explorer:
    return explorer


def replace(explorer: Explorer) -> Explorer:
    return explorer


def delete(name: str) -> bool:
    return True
