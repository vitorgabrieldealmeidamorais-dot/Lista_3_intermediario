#11.  A Fila da Cantina Interativa:  Crie a lista fila = ["Ana", "Pedro", "João"]. Use input() 
 #para perguntar o nome de um novo aluno que chegou e coloque-o no final da fila com 
 #.append(). Em seguida, atenda o primeiro da fila usando .pop(0), mostrando quem saiu 
 #para lanchar e como a fila ficou

cantina = ["Ana", "Pedro", "João"]
novo_aluno = input("Digite o nome do novo aluno que chegou: ")
cantina.append(novo_aluno)
aluno_atendido = cantina.pop(0)
print(f"Aluno atendido: {aluno_atendido}")
print(f"Fila atualizada: {cantina}")


 #12.  O Mochilão do Aventureiro:  Crie mochila = ["Corda", "Tocha", "Poção", "Mapa"]. Exiba 
 #na tela o item equipado (índice 0) e o último item (índice -1). Depois, substitua "Tocha" 
 #por "Lanterna Mágica" diretamente pelo índice e imprima a mochila atualizada

mochila = ["Corda", "Tocha", "Poção", "Mapa"]
print(f"Item equipado: {mochila[0]}")
print(f"Último item: {mochila[-1]}")
mochila[1] = "Lanterna Mágica"
print(f"Mochila atualizada: {mochila}")

 #13.  Porteiro do Corujão (in e len()):  Crie uma lista com o nome de 5 amigos convidados 
 #para uma noite de jogos. Peça ao usuário para digitar um nome e use if nome in 
 #convidados: para responder se a entrada está liberada ou barrada, exibindo também o 
 #total de convidados com len()

convidados = ["Lucas", "Mariana", "Rafael", "Camila", "Bruno"]
nome = input("Digite o nome do amigo que deseja convidar: ")

if nome in convidados:
    print(f"{nome} está convidado para a noite de jogos.")
else:
    print(f"{nome} não está convidado para a noite de jogos.")

print(f"Total de convidados: {len(convidados)}")

 #14.  Carrinho de Compras Dinâmico:  Comece com uma lista vazia carrinho = []. Crie um 
 #laço while True: que peça o nome de um produto ao usuário; se ele digitar "fim", 
 #encerre o loop com break, senão adicione o produto com .append(). Ao final, use um 
 #laço for para listar todos os itens comprados

carrinho = []
while True:
    produto = input("Digite o nome do produto (ou 'fim' para encerrar): ")
    if produto.lower() == "fim":
        break
    carrinho.append(produto)


 #15.  Consumo de Itens na Batalha:  Crie inventario = ["Espada", "Poção de Cura", "Bomba 
 #de Fumaça", "Elixir"]. Mostre a lista na tela, peça ao jogador para digitar o número do 
 #índice (0 a 3) do item que deseja usar, remova-o com .pop(indice) e exiba o item 
 #consumido e o que restou no inventário
 
inventario = ["Espada", "Poção de Cura", "Bomba de Fumaça", "Elixir"]
print(f"Inventário: {inventario}")
indice = int(input("Digite o número do índice (0 a 3) do item que deseja usar: "))
if 0 <= indice < len(inventario):
    item_usado = inventario.pop(indice)
    print(f"Item consumido: {item_usado}")
    print(f"Inventário restante: {inventario}")




 #16.  A Ficha Imutável do Herói:  Crie uma variável fixa NIVEL_MAXIMO = 99 e uma tupla 
 #perfil = ("Elfo", "Floresta Sombria", "Arco Longo"). Use print(f"...") para exibir a classe, o 
 #reino de origem, a arma inicial e o nível máximo permitido no jogo

NIVEL_MAXIMO = 99
perfil = ("Elfo", "Floresta Sombria", "Arco Longo")

print(f"Classe: {perfil[0]}")
print(f"Reino de Origem: {perfil[1]}")
print(f"Arma Inicial: {perfil[2]}")
print(f"Nível Máximo: {NIVEL_MAXIMO}")

 #17.  Distância no Mapa (Coordenadas):  Crie duas tuplas representando posições (x, y) 
 #em um mapa 2D: ponto_inicial = (10, 20) e bau_tesouro = (85, 140). Calcule a distância 
 #horizontal (bau_tesouro[0] - ponto_inicial[0]) e a vertical (bau_tesouro[1] - 
 #ponto_inicial[1]) e mostre quantos passos o herói precisa dar

ponto_inicial = (10, 20)
bau_tesouro = (85, 140) 

distancia_horizontal = bau_tesouro[0] - ponto_inicial[0]
distancia_vertical = bau_tesouro[1] - ponto_inicial[1]

print(f"Distância horizontal: {distancia_horizontal}")
print(f"Distância vertical: {distancia_vertical}")


 #18.  Calendário Escolar Protegido:  Guarde os 5 dias úteis da semana em uma tupla 
 #dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta"). Peça para o usuário 
 #digitar um número de 1 a 5, converta para o índice correto (numero - 1) e exiba o dia 
 #correspondente

dias_aula = ("Segunda", "Terça", "Quarta", "Quinta", "Sexta")
numero = int(input("Digite um número de 1 a 5 para saber o dia da aula: "))
if 1 <= numero <= 5:
    dia_correspondente = dias_aula[numero - 1]
    print(f"O dia correspondente é: {dia_correspondente}")
 

 #19.  Simulador de Cadeado (Testando o TypeError):  Crie a tupla servidor = 
 #("192.168.0.1", 8080, "Brasil"). Exiba os dados na tela, escreva em um comentário # 
 #servidor[1] = 9090 explicando por que o Python não permite alterar apenas a porta, e

SERVIDOR = {"192.168.0.1": 8080, "Brasil": 9090}
#SERVIDOR[1] = 9090 # Isso gera um TypeError porque tuplas são imutáveis, ou seja, seus elementos não podem ser alterados após a criação


#20.  Placar do Fliperama (Array 'i'):  Importe o módulo array (from array import array) e crie 
 #placares = array('i', [150, 320, 480, 900]). Peça uma nova pontuação inteira ao jogador, 
 #adicione ao final do array com .append() e exiba todas as pontuações registradas
 
from array import array
placares = array('i', [150, 320, 480, 900])
nova_pontuacao = int(input("Digite a nova pontuação: "))
placares.append(nova_pontuacao)
print("Pontuações registradas:")
for pontuacao in placares:
    print(pontuacao)


 #21.  Cardápio da Cantina com Centavos (Array 'f'):  Crie precos = array('f', [5.50, 3.25, 
 #12.00, 7.80]) usando ponto decimal. Peça o código do lanche (0 a 3) e o valor em 
 #dinheiro que o aluno tem. Use if/else para calcular o troco ou avisar quanto dinheiro 
 #falta

 precos = array('f', [5.50, 3.25, 12.00, 7.80])
codigo_lanche = int(input("Digite o código do lanche (0 a 3): "))
if 0 <= codigo_lanche < len(precos):
    valor_aluno = float(input("Digite o valor em dinheiro que você tem: "))
    preco_lanche = precos[codigo_lanche]
    if valor_aluno >= preco_lanche:
        troco = valor_aluno - preco_lanche
        print(f"Compra realizada! Seu troco é: R${troco:.2f}")
    else:
        falta = preco_lanche - valor_aluno
        print(f"Dinheiro insuficiente! Faltam R${falta:.2f} para comprar o lanche.")
 
 #22.  Unindo Baús na Cartela (Array com Variáveis):  Peça via input() o dano de 3 ataques 
 #consecutivos (convertidos para int()), guarde cada um em uma variável (golpe1, 
# golpe2, golpe3), organize todos dentro de danos = array('i', [golpe1, golpe2, golpe3]) e 
# use um for para somar e exibir o dano total do combo

input("Digite o dano do ataque 1: ")
golpe1 = int(input("Digite o dano do ataque 1: "))
input("Digite o dano do ataque 2: ")
golpe2 = int(input("Digite o dano do ataque 2: "))
input("Digite o dano do ataque 3: ")
golpe3 = int(input("Digite o dano do ataque 3: "))
baús = array('i', [golpe1, golpe2, golpe3])

     
 #23.  Cronômetro de Corrida (Array 'f' com Variáveis):  Peça o tempo (em segundos, float) 
# de 3 voltas de um carro na pista, armazene em variáveis separadas e depois 
 #coloque-as dentro de tempos = array('f', [...]). Percorra o array exibindo cada tempo 
 #formatado com duas casas decimais (:.2f)

tempo1 = float(input("Digite o tempo da volta 1 (em segundos): "))
tempo2 = float(input("Digite o tempo da volta 2 (em segundos): "))
tempo3 = float(input("Digite o tempo da volta 3 (em segundos): "))
tempos = array('f', [tempo1, tempo2, tempo3])

for tempo in tempos:
    print(f"{tempo:.2f}")

 #24.  Painel de Controles Arcade (Array 'u'):  Crie teclas = array('u', ['W', 'A', 'S', 'D']) e a 
 #lista direcoes = ["Cima", "Esquerda", "Baixo", "Direita"]. Use um laço for i in range(4): 
 #para imprimir na tela a relação completa (ex: Tecla W -> Mover para Cima)

teclas = array('u', ['W', 'A', 'S', 'D'])
direcoes = ["Cima", "Esquerda", "Baixo", "Direita"]

for i in range(4):
    print(f"Tecla {teclas[i]} -> Mover para {direcoes[i]}")

# 25.  Vetor de Fases e Estados (Lista Padronizada):  Como o array nativo não aceita 
 #palavras inteiras nem booleanos, crie duas listas homogêneas: fases = ["Floresta", 
 #"Caverna", "Castelo", "Vulcão"] e concluidas = [True, True, False, False]. Use um for 
 #com range(len(fases)) e um if/else para mostrar o status ("Concluída" ou "Bloqueada") 
 #de cada fase

fases = ["Floresta", "Caverna", "Castelo", "Vulcão"]
concluidas = [True, True, False, False]

for i in range(len(fases)):
    if concluidas[i]:
        print(f"{fases[i]}: Concluída")
    else:
        print(f"{fases[i]}: Bloqueada")


 #26.  Radar de Velocidade da Pista:  Defina uma constante  LIMITE_VELOCIDADE = 80 e 
 #um array registros = array('i', [65, 80, 95, 110, 72]). Percorra o array com um for e use 
 #if/elif/else para classificar cada veículo ("Dentro do limite", "Multa leve" até 100 km/h, ou 
 #"Multa grave" acima de 100 km/h)

LIMITE_VELOCIDADE = 80
registros = array('i', [65, 80, 95, 110, 72])

for velocidade in registros:
    if velocidade <= LIMITE_VELOCIDADE:
        print(f"{velocidade} km/h: Dentro do limite")
    elif velocidade <= 100:
        print(f"{velocidade} km/h: Multa leve")
    else:
        print(f"{velocidade} km/h: Multa grave")

 #27.  Boletim Escolar Automatizado:  Crie um array vazio notas = array('f', []). Use um laço 
 #for de 4 voltas para pedir as notas bimestrais (float) e inseri-las no array. Depois, some 
 #todas as notas, calcule a média e exiba "Aprovado" (>= 7.0), "Recuperação" (>= 5.0) 
 #ou "Reprovado" (< 5.0)

notas = array('f', [])
for i in range(4):
    nota = float(input(f"Digite a nota do {i+1}º bimestre: "))
    notas.append(nota)

soma = sum(notas)
media = soma / len(notas)

if media >= 7.0:
    print("Aprovado")
elif media >= 5.0:
    print("Recuperação")
else:
    print("Reprovado")


 #28.  Gestor de Fila de Atendimento (Menu em while):  Crie um programa com fila = [] e 
 #um menu while True: com as opções: 1 - Adicionar pessoa (.append), 2 - Chamar 
 #próximo (.pop(0)), 3 - Mostrar fila, 4 - Sair. Antes de usar .pop(0), verifique com if 
 #len(fila) > 0: para evitar que o programa quebre se a fila estiver vazia

fila = []
while True:
    print("\nMenu:")
    print("1 - Adicionar pessoa")
    print("2 - Chamar próximo")
    print("3 - Mostrar fila")
    print("4 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        pessoa = input("Digite o nome da pessoa a ser adicionada: ")
        fila.append(pessoa)
        print(f"{pessoa} foi adicionada à fila.")
        
    elif opcao == "2":
        if len(fila) > 0:
            proximo = fila.pop(0)
            print(f"{proximo} foi chamado para atendimento.")
        else:
            print("A fila está vazia. Ninguém para chamar.")
            
    elif opcao == "3":
        print("Fila atual:", fila)
        
    elif opcao == "4":
        print("Saindo do programa.")
        break
        
    else:
        print("Opção inválida. Tente novamente.")

#29.  Placar do Torneio de Robótica:  Crie uma tupla imutável equipes = ("Titãs", "Fênix", 
# "Dragões") e um array pontos = array('i', [0, 0, 0]). Durante 2 rodadas (for), peça a 
 #pontuação obtida por cada equipe e some no índice correspondente do array (pontos[i] 
 #+= valor). No final, exiba o placar oficial

equipes = ("Titãs", "Fênix", "Dragões")
pontos = array('i', [0, 0, 0])
valor = 0
for rodada in range(2):
    print(f"\nRodada {rodada + 1}:")
    for i in range(len(equipes)):
        valor = int(input(f"Digite a pontuação da equipe {equipes[i]}: "))
        pontos[i] += valor

print("\nPlacar oficial:")
for i in range(len(equipes)):
    print(f"{equipes[i]}: {pontos[i]} pontos")


#30.  O DESAFIO DO CHEFÃO (A Loja da Taverna):  Crie um sistema completo que integre 
#todos os organizadores em um único código:
 
 #○  Uma variável fixa OURO_INICIAL = 100. 
# ○  Uma tupla heroi = ("Aventureiro", "Guilda de Bronze"). 
# ○  Uma lista padronizada produtos = ["Espada de Aço", "Escudo", "Poção de 
 #Vida"] pareada com um array precos = array('f', [45.50, 30.00, 15.25]). 
# ○  Uma lista vazia mochila = []. 
# ○  Um laço while que mostre o catálogo com índices e preços, pergunte qual item 
# o jogador deseja comprar (ou -1 para sair), verifique com if/else se o ouro atual 
 #é suficiente, desconte o preço, adicione o item na mochila com .append() e, ao 
# sair, imprima a ficha completa do herói, os itens comprados e o ouro restante.

ouro_inicial = 100
heroi = ("Aventureiro", "Guilda de Bronze")
produtos = ["Espada de Aço", "Escudo", "Poção de Vida"]
precos = array('f', [45.50, 30.00, 15.25])
mochila = []
ouro = ouro_inicial
while True:
    print("\nCatálogo de Produtos:")
    for i in range(len(produtos)):
        print(f"{i} - {produtos[i]}: R${precos[i]:.2f}")
    escolha = int(input("Digite o índice do item que deseja comprar (ou -1 para sair): "))
    
    if escolha == -1:
        break
    elif 0 <= escolha < len(produtos):
        if ouro >= precos[escolha]:
            ouro -= precos[escolha]
            mochila.append(produtos[escolha])
            print(f"Você comprou {produtos[escolha]}! Ouro restante: R${ouro:.2f}")
        else:
            print("Ouro insuficiente para comprar este item.")
    else:
        print("Índice inválido. Tente novamente.")

print(f"\nFicha completa do herói:")
print(f"Nome: {heroi[0]}")
print(f"Guilda: {heroi[1]}")
print(f"Items na mochila: {', '.join(mochila)}")
print(f"Ouro restante: R${ouro:.2f}")