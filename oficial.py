# Constantes globais de criptografia
cripto = 1
descripto = 0

# variáveis globais para armazenar o último texto criptografado
ultimo_codigo = None
ultima_senha = None

# um mini hub para efeito de organização e estetica
def hub():
    print("\n=== HUB DE CRIPTOGRAFIA ===")
    print("1 - Criptografar texto")
    print("2 - Descriptografar texto recente")
    print("3 - Descriptografar novo texto")
    print("0 - Sair")
    print("===========================\n")

# Funções de criptografia e descriptografia
def cesar(palavra, senha, modo):
    # define o alfabeto usado (com acentos)
    alfabeto = "abcdefghijklmnopqrstuvwyzàáãâéêóôõíúçABCDEFGHIJKLMNOPQRSTUVWYZÀÁÃÂÉÊÓÕÍÚÇ"
    resultado = ""

    for i in palavra:
        caractere = alfabeto.find(i)
        if caractere == -1:
            resultado += i  # Caractere não encontrado → mantém o mesmo
        else:
            # criptografia ou descriptografia
            novo = caractere + senha if modo == cripto else caractere - senha
            novo = novo % len(alfabeto)
            resultado += alfabeto[novo]
    return resultado

# Função de cifra simples
def cifrar(palavra, chave):
    #Aqui definimos a variável resultado como vazia, igual feito anteriormente, para podermos atribuir outro valor sem complicações
    resultado = ""
    for i in palavra:
        #Aqui usamos um loop para ver os caracteres que estão dentro da palavra e usamos ord para
        #transformar o caractere em um número e soma a chave e um número qualquer, então usamos chr para converter o
        #novo valor gerado para caractere novamente
        resultado += chr(ord(i) + chave + 3)
    return resultado

# Função de decifra simples
def decifrar(palavra, chave2):
    resultado = ""
    for i in palavra:
        #Aqui fazemos o processo inverso da função cifrar
        resultado += chr(ord(i) - chave2 - 3)
    return resultado

def fazer():
    global ultimo_codigo, ultima_senha

    frase = str(input("Digite o texto que deseja criptografar: "))
    try:
        chave = int(input("Qual a senha? "))
    except ValueError:
        print("\nSenha inválida! Use apenas números.\n")
        return

    # criptografia
    primeira_cifra = cesar(frase, chave, cripto)
    cifra_final = cifrar(primeira_cifra, chave)

    # Armazena o último código e senha
    ultimo_codigo = cifra_final
    ultima_senha = chave

    print("\nAqui está a criptografia:", cifra_final, "\n")

# Função para descriptografar o último código gerado
def desfazer():
    global ultimo_codigo, ultima_senha

    if ultimo_codigo is None:
        print("\nSem nenhum código criptografado recentemente.\n")
        return

    try:
        chave2 = int(input("Digite a senha: "))
    except ValueError:
        print("\nSenha inválida! Use apenas números.\n")
        return

    if chave2 != ultima_senha:
        print("\nSenha incorreta! Não foi possível descriptografar.\n")
        return

    primeira_descifra = decifrar(ultimo_codigo, chave2)
    descifra_final = cesar(primeira_descifra, chave2, descripto)
    print("\nAqui está a descriptografia:", descifra_final, "\n")

# Função para descriptografar um novo texto fornecido pelo usuário
def desfazerNovo():
    # Descriptografa um texto digitado manualmente
    cifra_final = input("Digite o texto criptografado: ")
    try:
        # pedimos a senha novamente para servir como uma pequena camada a mais de proteção.
        chave2 = int(input("Digite a senha: "))
    except ValueError:
        print("\nSenha inválida! Use apenas números.\n")
        return

    primeira_descifra = decifrar(cifra_final, chave2)
    descifra_final = cesar(primeira_descifra, chave2, descripto)
    print("\nAqui está a descriptografia:", descifra_final, "\n")
# Loop principal de interação com o usuário
while True:
    hub()
    escolha = input("Escolha uma opção: ").strip()

    if escolha == "1":
        fazer()
    elif escolha == "2":
        desfazer()
    elif escolha == "3":
        desfazerNovo()
    elif escolha == "0":
        print("Ok, adeus!")
        break
    else:
        print("Opção inválida, tente novamente.\n")
