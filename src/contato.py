from typing import Any

from src.fone import Fone


class Contato:

    def __init__(self, nome):
        self.nome = nome
        self.fones = []

    def getName(self) -> str:
        return self.nome

    def getQuantidadeFones(self) -> int:
        return len(self.fones)

    def getFones(self) -> list[Any]:
        return self.fones

    def adicionarFone(self, fone: Fone) -> bool:
        self.fones.append(fone)
        if self.fones[-1].validarNumero(self.fones[-1].getNumero()):
            return True
        self.fones.pop()
        return False

    def removerFone(self, index: int) -> bool:
        if index == -1:
            return False
        if len(self.fones)-1 >= index:
            self.fones.pop(index)
            return True
        return False
