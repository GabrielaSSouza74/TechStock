# ===================================================== 
# TechStock - Controle de estoque TechPoint
# Aluna: Gabriela da Silva Souza
# =====================================================

print("=====================================================")
print("   TECHSTOCK - TECHPOINT")
print("=====================================================")

contador = 1
while contador <= 3:
    print("Volta", contador)
    contador = contador + 1
print("Fim!")

contador = 0
soma = 0
numero = int(input("Digite um número (0 para sair): "))
while numero != 0:
    contador = contador + 1
    soma = soma + numero   
    numero = int(input("Digite um número (0 para sair): "))
    print("Você digitou", contador, "números")
    print("A soma dos números digitados é:", soma)


for i in range(1, 4):
    print("Volta", i)  
print("Fim!")


for numero in range(1, 8):
    if numero ==3:
        continue
    if numero == 6:
        break  
    print(numero)
print("Fim!")   


for linha in range(1, 3):
    for coluna in range(1, 4):
        print("Linha", linha, "Coluna", coluna)


produto =  {
    "codigo": 101,
    "nome" : "Teclado",
    "quantidade": 15,
    "preco":89.90
}

print(produto["nome"])
produto["preco"] = 99.90
print(produto)

produtos = []
produtos.append(produto)
produtos.append({"codigo": 102, "nome": "Mouse", "quantidade": 20, "preco": 45.50})

print(len(produtos))
print(produtos[1]["nome"])

alunos = [
    {"matricula" : 1, "nome" :"Ana"},
    {"matricula" : 2, "nome" :"Bruno"},
    {"matricula" : 3, "nome" :"Carla"},
]

procurada = 2
achou = False

for aluno in alunos:
    print("Olhando:" , aluno["nome"])
    if aluno["matricula"] == procurada:
        achou = True
        break
print("Achou?", achou)


alunos = [
    {"matricula" : 1, "nome" :"Ana", "nota" : 7.5},
    {"matricula" : 2, "nome" :"Bruno", "nota" : 6.0},
]
procurada = 2
encontrado = None

for aluno in alunos:
    if aluno["matricula"] == procurada:
        encontrado = aluno
        break

if encontrado is None:
    print("Matricula não encontrada")
else:
    encontrado["nota"] = 8.0 #muda só a nota
    print(alunos[1]) #a lista tambem mudou


carrinho = [
    {"item" : "Caneta", "qtd" : 3, "preco" : 2.50},
    {"item" : "Caderno", "qtd" : 2, "preco" : 18.00},
]

total = 0
for compra in carrinho:
    subtotal =  compra["qtd"] * compra["preco"]
    total += subtotal
    print(f"{compra['item']}: R$ {subtotal:.2F}")

print(f"Total: R$ {total:.2f}")


def saudacao():
    print("Olá")
    print("Bem-vindo(a) ao TechStock")

print("Antes de chamar")
saudacao()
saudacao()
print("Depois de chamar")

def dobro(numero):
    resultado = numero * 2 
    return resultado

x = dobro(5)
print(x)
print(dobro(10) + 1)


def soma_print(a, b):
    print(a + b)

def soma_return(a, b):
    return a + b

r1 =  soma_print(2, 3)
r2 = soma_return(2, 3)
print("r1 =", r1)
print("r2 =", r2)


alunos = [
    {"matricula" : 1, "nome" :"Ana"},
    {"matricula" : 2, "nome" :"Bruno"},
    {"matricula" : 3, "nome" :"Carla"},
]

def procurar_aluno(matricula):
    for aluno in alunos:
        print("Olhando:", aluno["nome"])
        if aluno ["matricula"] == matricula:
            return aluno
        return None
print(procurar_aluno(2))
print(procurar_aluno(9))


def calcular():
    total = 10
    print("Dentro:", total)

calcular()
print("Fora", total)


produtos = [
    {"codigo": 101, "nome": "Teclado", "quantidade": 15, "preco": 89.90},
    {"codigo": 102, "nome": "Mouse", "quantidade": 20, "preco": 45.50}
]

def buscar_produto(codigo):
    for produto in produtos:
        if produto["codigo"] == codigo:
            return produto
        return None


# exemplo: opção de exclusão
codigo = 101
encontrado = buscar_produto(codigo)
if encontrado is None:
    print("Produto não encontrado")
else:
    produtos.remove(encontrado)
    print("Produto removido!")

print(len(produtos))



pilha = []

pilha.append("prato 1")
pilha.append("prato 2")
pilha.append("prato 3")
print(pilha)

topo = pilha.pop()
print("Saiu:", topo)
print(pilha)


texto = "Olá"
historico = []

historico.append(texto)
texto = texto + ", mundo"

historico.append(texto)
texto = texto + "!"

print(texto)
texto = historico.pop()
print("Ctrl+z:", texto)
texto = historico.pop()
print("Ctrl+z:", texto)



