from src.contato import Contato
from src.identificador import Identificador


class Agenda:

    def __init__(self):
        self.contatos = []

    def getContatos(self) -> list:
        return self.contatos

    def getQuantidadeDeContatos(self) ->  int:
        return len(self.contatos)

    def getContato(self, nome:str) -> Contato:
        for i in range(self.getQuantidadeDeContatos()):
            if self.contatos[i].getName() == nome:
                return self.contatos[i]
        return None

    def adicionarContato(self, contato: Contato) -> bool:
        if self.getQuantidadeDeContatos() != 0:
            for i in range(len(self.contatos)):
                if contato.getName() in self.contatos[i].getName():
                    for j in range(contato.getQuantidadeFones()):
                        self.contatos[i].adicionarFone(contato.getFones()[j])
                    return False
        self.contatos.append(contato)

        nomes_organizados = []
        contatos_organizados = []
        for i in range(len(self.contatos)):
            nomes_organizados.append(self.contatos[i].getName())
            nomes_organizados.sort()
        for i in range(self.getQuantidadeDeContatos()):
            for j in range(len(self.contatos)):
                if self.contatos[j].getName() == nomes_organizados[i]:
                    contatos_organizados.append(self.contatos[j])
        self.contatos = contatos_organizados

        if self.contatos[-1].getFones() == []:
            self.contatos.pop()
            return False
        return True

    def removerContato(self, nome: str) -> bool:
        for i in range(len(self.contatos)):
            if self.contatos[i].getName() == nome:
                self.contatos.pop(i)
                return True
        return False

    def removerFone(self, nome:str, index: int) -> bool:
        for i in range(len(self.contatos)):
            if self.contatos[i].getName() == nome:
                if self.contatos[i].getQuantidadeFones() >= index:
                    self.contatos[i].removerFone(index)
                    return True
        return False

    def getQuantidadeDeFonesPorIdentificador(self, identificador: Identificador) -> int:
        contador_celular = 0
        contador_casa = 0
        contador_trabalho = 0
        if identificador == identificador.CELULAR:
            for i in range(len(self.contatos)):
                for j in range(self.contatos[i].getQuantidadeFones()):
                    if self.contatos[i].getFones()[j].getIdentificador() == identificador:
                        contador_celular += 1
            return contador_celular
        elif identificador == identificador.CASA:
            if identificador == identificador.CELULAR:
                for i in range(len(self.contatos)):
                    for j in range(self.contatos[i].getQuantidadeFones()):
                        if self.contatos[i].getFones()[j].getIdentificador() == identificador:
                            contador_casa += 1
            return contador_casa
        elif identificador == identificador.TRABALHO:
            for i in range(len(self.contatos)):
                for j in range(self.contatos[i].getQuantidadeFones()):
                    if self.contatos[i].getFones()[j].getIdentificador() == identificador:
                        contador_trabalho += 1
            return contador_trabalho

    def getQuantidadeTotalDeFones(self) -> int:
        contador = 0
        for i in range(len(self.contatos)):
            contador += self.contatos[i].getQuantidadeFones()
        return contador

    def pesquisar(self, expressao:str) -> list:
        resultado = []
        for i in range(len(self.contatos)):
            if expressao in self.contatos[i].getName():
                resultado.append(self.contatos[i])
            for j in range(self.contatos[i].getQuantidadeFones()):
                if expressao in self.contatos[i].getFones()[j].getNumero():
                    resultado.append(self.contatos[i])
        return resultado