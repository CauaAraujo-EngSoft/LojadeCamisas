# Mensagem de boas-vindas e nome e sobrenome
print('Bem-vindo a Fábrica de Camisetas do Cauã Araujo de Andrade')
print('-' * 58)

# Exibição do Menu
print('Opções de modelos desejados')
print('MCS - Manga Curta Simples')
print('MLS - Manga Longa Simples')
print('MCE - Manga Curta Com Estampa')
print('MLE - Manga Longa Com Estampa')
print()

# Função que pergunta o modelo desejado e retorno o preço unitário
def escolha_modelo():
    while True:
        modelo = input('Digite um dos modelos desejados: ').upper()
        if modelo == 'MCS':
            return 1.80
        elif modelo == 'MLS':
            return 2.10
        elif modelo == 'MCE':
            return 2.90
        elif modelo == 'MLE':
            return 3.20
        else:
            # Mensagem caso o modelo não seja válido
            print('Modelo inválido. Escolha outro Novamente.')

# Armazena o preço do modelo escolhido
preco_modelo = escolha_modelo()
print()

# Função que pergunta a quantidade de camisetas e calcula o desconto
def num_camisetas():
    while True:
        try:
            quantidade = int(input('Digite quantas camisetas desejada: '))

            # Validação de quantidade
            if quantidade == 0:
                print('Quantidade inválida. Tente Novamente')
                continue
            elif quantidade > 20000:
               print('Não aceitamos este tanto de camisetas.')
               print('Por favor, digite novamente outro valor. ')
               continue
            elif quantidade < 0:
               print('Quantidade inválida. Tente novamente.')
               continue

            # Cálculo dos desconto
            if quantidade < 20:
               desconto = 0
            elif quantidade < 200:
               desconto = 5
            elif quantidade < 2000:
                desconto = 7
            else:
                desconto = 12
            return quantidade, desconto
        except ValueError:
            # Apresenta a mensagem de erro, e retorna a mesma pergunta caso digite algo que não seja número
            print('Este valor é inválido. Por favor digite um número inteiro')

# Armazena a quantidade de camisetas e o desconto
quantidade, desconto = num_camisetas()
print()

# Menu das opções do frete
print('Escolha o tipo de frete: ')
print('1 - Frete por transportadora - R$ 100.00')
print('2 - Frete por Sedex - R$ 200.00')
print('0 - Retirada do pedido na fábrica - R$ 0.00')

# Função que pergunta e retorna o valor do frete
def frete():
    while True:
        opcao = input('Escolha o serviço de frete: ')
        if opcao == '0':
            return 0
        elif opcao == '1':
            return 100
        elif opcao == '2':
            return 200
        else:
            # Mensagem de erro caso o usuário digitar uma opção inválida
            print('Não temos esta opção de frete, Por favor, escolha 0, 1 ou 2.')
            print()

# Armazena o valor do frete escolhido
valor_frete = frete()

# Cálculo do valor final com desconto e frete
desconto_decimal = desconto / 100
preco_com_desconto = preco_modelo * quantidade * (1 - desconto_decimal)
total = preco_com_desconto + valor_frete

# Apresentação dos resultados finais
print()
print(f'Quantidade: {quantidade} unidades')
print(f'Preço unitário: R$ {preco_modelo:.2f}')
print(f'Desconto aplicado: {desconto}%')
print(f'Preço total com desconto: R$ {preco_com_desconto:.2f}')
print(f'Frete: R$ {valor_frete:.2f}')
print(f'Valor total a pagar: R$ {total:.2f}')
