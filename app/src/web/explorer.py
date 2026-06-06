from fastapi import APIRouter
from model.explorer import Explorer
import fake.explorer as service


router = APIRouter(prefix='/explorers')


@router.get('/')
def get_all() -> list[Explorer]:
    return service.get_all()


@router.get('/{name}')
def get_one(name: str) -> Explorer | None:
    return service.get_one(name)


@router.post('/')
def create(explorer: Explorer) -> Explorer:
    return service.create(explorer)


@router.patch('/')
def update(explorer: Explorer) -> Explorer:
    return service.update(explorer)


@router.put('/')
def replace(explorer: Explorer) -> Explorer:
    return service.replace(explorer)


@router.delete('/{name}')
def delete(name: str):
    return service.delete(name)
