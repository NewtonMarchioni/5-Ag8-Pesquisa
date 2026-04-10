#Programa para coleta de dados e opinião - 50 participantes

#Contadores começam com zero
qtd_excelente = 0
qtd_bom = 0
qtd_ruim = 0

# Estrutura de Repetição FOR para 50 pesquisas
for pesquisa in range(1,51):

# Estrutura de Repetição FOR para 10 pesquisas
#for pesquisa in range(1,11):

    print(f"\nPesquisa nr.: ", {pesquisa})

    #Entrada de dados
    nome = input("Informe seu nome: ").strip()
    idade = int(input("Informe sua idade: "))
    opiniao = int(input("Qual sua opinião sobre o atendimento?\n(1-Excelente)\n(2-Bom)\n(3-Ruim)\nDigite aqui: "))

    #Processamento - Estrutura de decisão
    if opiniao == 1:
        qtd_excelente = qtd_excelente + 1
    elif opiniao == 3:
        qtd_ruim = qtd_ruim + 1

# Saída - Resultados da Pesquisa
print("\n\n*** RESULTADO DA PESQUISA ***")
print(f"\nQuantidade de EXCELENTE = {qtd_excelente}")
print(f"Quantidade de RUIM: {qtd_ruim}\n")
exit