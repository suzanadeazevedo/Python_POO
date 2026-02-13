# Declaração de classe

class Gafanhoto:
    """
        Essa classe cria uma Gafanhoto, que é um(a) aluno(a) do Guanabara, tendo um nome e idade.]
        Para criar uma nova pessoa, use:
        variavel = Gafanhoto("nome", idade)
        """

    def __init__(self,nome = "", idade = 0):  # Método_construtor
        self.nome = nome  # Atributos de instancia
        self.idade = idade

    # Metodos de instancia
    def aniversario(self):
        self.idade = self.idade + 1

    def __str__(self): #diminui codigo ao nao necessitar da variavel "mensagem, Dunder method"
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos"

    def __getstate__(self):
        return f"Estado: nome = {self.nome} ;  idade = {self.idade}"


# Declaração de Objetos



gafanhoto_um = Gafanhoto("Suzana", 36)
gafanhoto_um.aniversario()
print()
print(gafanhoto_um)
print(40 * "-")

gafanhoto_dois = Gafanhoto("Du", 9)
gafanhoto_dois.aniversario()
print(gafanhoto_dois)
print(40 * "-")

print(gafanhoto_um.__doc__) #Dunder Attribute
print(gafanhoto_um.__dict__)
print(gafanhoto_um.__getstate__())
print(gafanhoto_um.__class__)