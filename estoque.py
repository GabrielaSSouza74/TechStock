# ===================================================== 
# TechStock - Controle de estoque TechPoint
# Aluna: Gabriela da Silva Souza
# =====================================================

print("=====================================================")
print("   TECHSTOCK - TECHPOINT")
print("=====================================================")

produtos = []
historico = [] #pilha: o ultimo que entra é o primeiro que sai
fila_reposicao = []  #fila: o primeiro que entra é o primeiro que sai


def exibir_menu():
    print()
    print("============== MENU ==============")
    print("[1] - Registrar entrada")
    print("[2] - Registrar saída")
    print("[3] - Vendas em sequência")
    print("[4] - Ficha do produto")
    print("[5] - Gráfico do estoque")
    print("[6] - Inventário por prateleira")
    print("[7] - Relatório do dia")
    print("[10] - Buscar produto por código ")
    print("[11] - Atualizar dados do produto ")
    print("[12] - Relatório geral de estoque ")
    print("[0] - Sair")

def buscar_produto(codigo):
    for produto in produtos:
        if produto["codigo"] == codigo:
            return produto
        return None

# mostra os dados de um produto
def mostrar_produto(produto):
    print("Nome:", produto["nome"])
    print("Quantidade:", produto["quantidade"])
    print(f"Preço: R$ {produto['preco']:.2f}")

# calcula quantidade x preço de um produto
def calcular_subtotal(produto):
    return produto["quantidade"] * produto["preco"]

def cadastrar_produto():
    codigo = int(input("Código do produto: "))
    if buscar_produto(codigo) is not None:
                print("Erro: Código já cadastrado!")
    else:
                nome = input("Digite o nome do produto: ")
                quantidade = int(input("Digite a quantidade em estoque: "))
                preco = float(input("Digite o preço do produto: "))
    
                novo_produto = {
                    "codigo": codigo,
                    "nome": nome,
                    "quantidade": quantidade,
                    "preco": preco,
                }
                produtos.append(novo_produto)
                print("Produto cadastrado com sucesso!")


def listar():
    if not produtos:
        print("Nenhum produto cadastrado.")
        return
    print("\n=====Produtos cadastrados=====")
    baixo = 0
    for indice in range(len(produtos)):
        produto = produtos[indice]
        situacao = ""
        if produto["quantidade"] == 0:
            situacao = " - SEM ESTOQUE"
        if produto["quantidade"] < 5:
            baixo += 1
        print(
            f'{indice + 1}. {produto["nome"]} - Quantidade: {produto["quantidade"]} - Preço: R$ {produto["preco"]:.2f}{situacao}'
        )
    print(f"Tipos de produtos: {len(produtos)}")
    print(f"Produtos com menos de 5 unidades: {baixo}")
    
def consultar_produto():
    codigo = int(input("Código para buscar"))
    encontrado = buscar_produto(codigo)

    if encontrado is None:
        print("Produto não encontrado")

    else:
        mostrar_produto(encontrado)

def atualizar_produto():
        codigo_busca = int(input("Código para buscar: "))
        encontrado = buscar_produto(codigo_busca)
        if encontrado is None:
            print("Produto não encontrado.")
        else:
            print("1 - Alterar nome")
            print("2 - Alterar quantidade")
            escolha = input("Escolha: ")

            if escolha == "1":
                encontrado["nome"] = input("Novo nome: ")
                print("Nome atualizado!")
            elif escolha == "2":
                nova_qtd = int(input("Nova quantidade: "))
                if nova_qtd < 0:
                    print("Quantidade inválida!")
                else:
                    encontrado["quantidade"] = nova_qtd
                    print("Quantidade atualizada!")
            else:
                print("Opção inválida.")


def relatório():
    total_estoque = 0
    print("===== RELATÓRIO GERAL =====")

    for produto in produtos:
            subtotal = produto["quantidade"] * produto["preco"]
            total_estoque += subtotal
            print(f"{produto['codigo']} - {produto['nome']}")
            print(f"Quantidade: {produto['quantidade']}")
            print(f"Preço unitário: R$ {produto['preco']:.2f}")
            print(f"Subtotal: R$ {subtotal:.2f}")
            print("-" * 30)

    print(f"Total do estoque: R$ {total_estoque:.2f}")

def registrar_saida():
    codigo = int(input("Código do produto: "))
    encontrado = buscar_produto(codigo)

    if encontrado is None:
        print("Produto não encontrado.")
    else:
        quantidade = int(input("Quantidade que está saindo: "))
        if quantidade <= 0:
            print("Quantidade inválida!")
        elif encontrado["quantidade"] < quantidade:
            print("Quantidade insuficiente!")
        else:
            encontrado["quantidade"] -= quantidade
            print("Saída registrada!")

def vendas_em_sequencia():
    print("--- Vendas em sequência ---")
    codigo = int(input("Código do produto: "))
    encontrado = buscar_produto(codigo)

    if encontrado is None:
        print("Produto não encontrado.")
    else:
        total_vendas = int(input("Quantas vendas você quer registrar? "))
        for i in range(1, total_vendas + 1):
            saida = int(input(f"Quantidade da venda {i}: "))
            if saida <= 0:
                print("Quantidade inválida! Digite um valor maior que zero.")
            elif saida > encontrado["quantidade"]:
                print("Erro: Quantidade insuficiente em estoque.")
            else:
                encontrado["quantidade"] -= saida
                print(
                    f"Venda {i} registrada. Estoque atual: {encontrado['quantidade']}"
                )

def ficha_produto(produto):
    print("\n---------- Ficha do Produto ----------")
    print("Código:", produto["codigo"])
    print("Produto:", produto["nome"])
    print(f"Preço: R$ {produto['preco']:.2f}")
    print("Quantidade:", produto["quantidade"])
    # Se você também tiver o estoque mínimo, pode adicionar aqui:
    # print("Estoque Mínimo:", produto["estoque_minimo"])

    valor_total = round(produto["preco"] * produto["quantidade"], 2)
    print(f"Valor total em estoque: R$ {valor_total:.2f}")

def grafico_estoque():
    print("--- Gráfico do Estoque ---")
    for produto in produtos:
        barra = "#" * produto["quantidade"]
        print(f"{produto['nome']}: {barra} ({produto['quantidade']})")

def inventario_por_prateleira():
    print("--- Inventário por prateleira ---")
    prateleiras = int(input("Quantas prateleiras guardam o produto? "))
    caixas = int(input("Quantas caixas tem cada prateleira? "))
    total_contado = 0

    for p in range(1, prateleiras + 1):
        contagem = int(input(f"Quantas caixas na prateleira {p}: "))
        total_contado += contagem

    total_esperado = prateleiras * caixas

    print(f"Total contado: {total_contado} caixas.")
    print(f"Total esperado: {total_esperado} caixas.")

    if total_contado == total_esperado:
        print("Estoque correto!")
    else:
        print("Divergência no estoque detectada!")

def relatorio_do_dia():
    print()
    print("--- Relatório do Dia ---")
    print("Entradas registradas:", qtd_entradas)
    print("Vendas registradas:", qtd_vendas)
    print("Unidades vendidas:", unidades_vendidas)
    print("Faturamento: R$", round(fat_total, 2))
    if qtd_vendas > 0:
        media = unidades_vendidas / qtd_vendas
        print("Média de unidades por venda:", round(media, 2))

def registrar_historico(produto, descricao):
    registro = {
        "codigo": produto["codigo"],
        "quantidade_antes": produto["quantidade"],
        "descricao": descricao,
    }
    historico.append(registro)

        
while True:
    codigo = input("Código do produto: ")
    if codigo != "":
        break
    print("O código não pode ser vazio.")

while True:
    nome = input("Nome do produto: ")
    if nome != "":
        break
    print("Nome inválido! Não pode ser vazio.")

while True:
    preco = float(input("Preço unitário: "))
    if preco > 0:
        break
    print("Erro: O preço deve ser maior que zero.")

while True:
    quantidade = int(input("Quantidade inicial em estoque: "))
    if quantidade >= 0:
        break
    print("Erro: A quantidade não pode ser negativa.")

while True:
    estoque_minimo = int(input("Estoque mínimo desejado: "))
    if estoque_minimo >= 0:
        break
    print("Erro: O estoque mínimo não pode ser negativo.")

# Etapa 4: Variáveis de Contadores e Acumuladores
qtd_entradas = 0
qtd_vendas = 0
unidades_vendidas = 0
fat_total = 0.0

# Etapa 2: Menu Principal
opcao = ""
while opcao != "0":
    exibir_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        # Etapa 3: Validação da entrada
        cadastrar_produto()
        
    elif opcao == "2":
        # Etapa 3: Validação da saída
         registrar_saida()
         registrar_historico()
         encontrado["quantidade"] = ler_quantidade("Nova quantidade")
         savar_estoque()
         print("Quantidade atualizada")

         

    elif opcao == "3":
        # Etapa 6: Venda em sequência
       vendas_em_sequencia()

    elif opcao == "4":
        # Ficha do produto
        ficha_produto()

    elif opcao == "5":
        # Etapa 5: Gráfico do estoque
        grafico_estoque()

    elif opcao == "6":
        # Etapa 7: Inventário por prateleira
        inventario_por_prateleira()

    elif opcao == "7":
        # Etapa 4: Relatório do dia
        relatorio_do_dia()

        print("---------------------------")

    elif opcao == "10":
        consultar_produto()
            
    elif opcao == "11":
        atualizar_produto()
            
    elif opcao == "12":
        relatório()

    elif opcao == "0":
        print("Encerrando o TechStock... Até logo!")
    else:
        print("Opção inválida. Tente novamente.")


