# Declaração de classe

class Gafanhoto:


    def __init__(self):  # método_construtor
        self.nome = ""  # Atributos de instancia
        self.idade = 0

    # Metodos de instancia
    def aniversario(self):
        self.idade = self.idade + 1

    def mensagem(self):
        return f"{self.nome} é Gafanhoto(a) e tem {self.idade} anos"


# Declaração de Objetos

gafanhoto_um = Gafanhoto()

gafanhoto_um.nome = "Suzana"
gafanhoto_um.idade = 36

print(40 * "-")
print(gafanhoto_um.mensagem())

gafanhoto_um.aniversario()

print(40 * "-")
print(gafanhoto_um.mensagem())
