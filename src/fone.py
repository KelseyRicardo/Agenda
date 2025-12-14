from src.identificador import Identificador


class Fone:

    def __init__(self, identificador: Identificador, numero: str):
        self.identificador = identificador
        self.numero = numero

    @staticmethod
    def validarNumero(numero) -> bool:
        possiveis = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "(", ")", "-"]
        for i in range(0, len(numero)):
            if numero[i] not in possiveis:
                return False
        return True

    def getIdentificador(self) -> Identificador:
        return self.identificador

    def getNumero(self) -> str:
        return self.numero
