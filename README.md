⚙️ Programa Pesquisa de Satisfação 

🧿 Objetivo: Obter dados e opinião dos Entrevistados e exibir Consolidado de Satisfação 💡

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

Este projeto, em Python 🐍, foi criado para praticar a estrutura de repetição FOR

🀄 O programa solicita nome, idade e pergunta sobre o grau de satisfação com o atendimento (1- Excelente;2- Bom; 3- Ruim) e dever ser aplicado em 50 entrevistas. Ao final, consolidar as opiniões Excelentes e Ruins.



👾 Para os cálculos:
    1. Necessitamos de 3 contadores para as respostas Excelente, Bom e Ruim, iniciando em zero.
    
    qtd_excelente = 0
    
    qtd_bom = 0
    
    qtd_ruim = 0

    2. Utilizamos a estrutura FOR para que o programa contar as 50 pesquisas aplicadas.

    📌 Estrutura FOR:
        for i in range(1,51).   

    3. Foi utilizada uma estrutura de decisão apresentando apenas o consolidado de Excelente e Ruim, conforme pedido no enunciado.
    if opiniao == 1:
        qtd_excelente = qtd_excelente + 1
    elif opiniao == 3:
        qtd_ruim = qtd_ruim + 1

📋 Instruções:
   1. Informe seu nome (texto);
   2. Informe sua idade (número inteiro);
   3. Qual sua opinião sobre o atendimento? (número inteiro).
