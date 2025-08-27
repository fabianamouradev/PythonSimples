print("hello world")
idade = 25
print(idade)
print("testando python")

idade = 37
print(idade)

#Este sinal serve para comentar um código para que o usuário saiba o que esse código faz

"""
Usando 3 aspas podemos
comentar em várias linhas
assim quando o código for executado o script pula estas linhas
"""

print ("scrpit executado com sucesso!")


#Principais tipos de variáveis

#Inteiro (int) São números inteiros sem decimais
inteiro = 42
print(inteiro)

"""
Para chamar a variável inteiro, como na demonstração acima, inteiro seria a variável como exemplo 
Apartamento, que deve ser feito assim também, a variável do nome ele ja entende como inteiro:
"""

inteiro = 42
print("inteiro", inteiro)

Apartamento = 42
print("inteiro:", Apartamento)

#Flutuante (float) São números inteiros que aceitam decimais
flutuante = 42.1
print("flutuante:", flutuante)

#Complexo (complex) São números complexos que tem uma parte real e uma parte imaginária
complexo = 3 + 5j
print("complexo:", complexo)

#Strings (str) são sequência de caracteres, textos
texto = "Olá mundo!"
print("texto:", texto)

#Listas (list) são uma coleção odenada e mutável(siginifca que depois de criado podemos mudar os elementos)
lista = [1, 2, 3, 4]
print("lista:", lista)

#Tuplas (tuple) são uma coleção odenada e imutável(siginifca que depois de criado não podemos mudar os elementos) 
tupla = (1, 2, 3, 4, 5)
print("tupla:", tupla)

"""
#Conjuntos (set) são uma coleção não ordenadas (do jeito que colocar vai ficar, não precisam em ordem)
de itens únicos (ou seja, são valores que não se repetem)
"""
conjuntos = {1, 2, 3, 4, 5, 6}
print("conjuntos:", conjuntos)

#Dicionários (dict) são uma coleção não ordenada de pares chaves-valor
dicionario = {"chave":"valor"}
print("dicionario:", dicionario)

#Booleanos (bool) São de valores verdadeiro ou falso
booleano = True
print("booleano:", booleano)

#Nenhum (none) São um tipo especial que representa ausência de valor
nenhum = None
print("nonetype (none):", nenhum)


#Variáveis 

nome = "Nicole"
idade = 27
nacionalidade = "Brasileira"

print("Nome:", nome)
print("Idade:", idade)
print("Nacionalidade:", nacionalidade)
print("Nome:", nome, ", Idade:", idade, ", Nacionalidade", nacionalidade)


#Podemos obter o tipo da variável utilizando a função type

"""
Nome = str("Ana Paulo"): A string "Ana Paula é passada a função str(), que 
retorna a mesma string. A função str(), é necessária neste caso posi "Ana Paula" já é uma string.
A variável nome é atribuida a essa string.

Idade = int(31): O número 31 é passado para a função int(), que retorna o mesmo número
Novamente a função int() também é desnecessária aqui, pois 31 é um número inteiro.
A variável idade é atribuida a esse valor inteiro.

print(type(nome)) : A função type() retorna o tipo de variável nome, que é <class "str">, já que
nome é uma string, esse valor então é impresso resultando na saída:
"""

nome = "Ana Paula"
idade = 31

print(type(nome))
print(type(idade))


#As variáveis diferencias letras minúsculas de letras maiúsculas

i = 30
I = "Ana"

print(i)
print(I)


#Podemos atribuir valores as veriáveis
"""
O código está utilizando o desempacotamente de tuplas para atribuir várias
variáveis a uma linha e em seguida, imprimir essas variáveis.

var1, var2, var3, var4 = "Texto 1", "Texto 2", "Texto 3", "Texto 4"

Nesta linha, quatro string são atribuídas a 4 variáveis respectivas em uma única operação.
A variável var1 é atribuída a string "Texto 1",
var2 a strinf "Texto 2"
var2 a strinf "Texto 3"
var2 a strinf "Texto 4"

"""


var1, var2, var3, var4 = "Texto 1", "Texto 2", "Texto 3", "Texto 4"

print(var1)
print(var2)
print(var3)
print(var4)


#Podemos atribuir o mesmo valor a várias variáveis em uma única linha

var1 = var2 = var3 = var4 = "Ana Paula"

print(var1)
print(var2)
print(var3)
print(var4)


var1, var2, var3, var4 = "Ana Paula", "Julia", "Fabiana", "Jailma"

print(var1)
print(var2)
print(var3)
print(var4)


#Se tiver uma coleção de valores em uma lista podemos extrair em variáveis. Isso é chamado de descompactar.

exemplo = "Ana Paula", "Julia", "Fabiana", "Jailma"
var1, var2, var3, var4 = exemplo

print(var1)
print(var2)
print(var3)
print(var4)


#
#A vírgula aceita letras e números 
#O + não aceita números

nome = "Ana Paula"
print("O nome dela é", nome)

nome = "Ana Paula"
print("O nome dela é " + nome)

# Se colocarmos com o + "A idade dela é" e puxarmos a idade, irá dar erro.


#Para juntar textos e variáveis em Python usamos os caracteres , ou +

nome = "Thuane"
sobrenome = "Alves"

print("O nome dela é " + nome)
print("Nome Completo: " + nome + " " + sobrenome)


#Exercícios de variáveis em Python

# 1. Declare uma variável chamada "idade" e atribua o valor de 25 a ela

# 2. Declare uma variável chamada "nome" e atribua o valor João a ela

# 3. Declare uma variável chamada "saldo" e atribua o valor 100.50 a ela

# 4. Crie uma variável chamada "soma" e atribua a ela a soma das variáveis idade e saldo

# 5. Imprima na tela o valor da variável "soma"



idade = 25
nome = "João"
saldo = 100.50

print("Idade:", idade)
print("Nome:", nome)
print("Saldo:", 100.50)

soma = idade  + saldo
print("Soma:", soma)

print("A soma é:", soma)


# Exercícios de variáveis em Python

# 1. Crie uma variável chamada "nota1" e atribua o valor de 7.5 a ela

# 2. Crie uma variável chamada "nota2" e atribua o valor de 8.3 a ela

# 3. Crie uma variável chamada "nota3" e atribua o valor de 6.9 a ela

# 4. Calcule a média das três notas e atribua o resultado a variável chamada "média"

# 5. Imprima na tela o valor da variável "média" formatado com duas casa decimais

nota1 = 7.5
nota2 = 8.3
nota3 = 6.9

média = float(nota1 + nota2 + nota3) / 3 

print("Nota 1:", nota1)
print("Nota 1:", nota2)
print("Nota 1:", nota3)

print("Média:", média)
print("A Média foi de:", média)
print("A Média foi de:", format(média, ".2f"))


#Exercícios 

# 1. Nome: Inicie declarando uma variável chamada nome e atribua seu próprio nome como um valor (string).
nome = "Fabiana"

# 2. Idade e Ano Atual: Em seguida, crie duas variáveis: idade, onde você deve atribuir sua idade atual como um valor (inteiro), e ano_atual, para o qual você deve atribuir o ano atual.
idade = 37
anoatual = 2025
print("Idade:", idade)
print("Ano Atual:", anoatual)

# 3. Ano de Nascimento: Calcule o ano em que você nasceu com base nas variáveis idade e ano_atual. Armazene o resultado em uma variável chamada ano_nascimento.
anonascimento = anoatual - idade
print("Ano de Nascimento:", anonascimento)

# 4. Previsão de Idade: Considerando que você fará aniversário em dois meses, incremente a variável idade em 1.
idade = 37
mesesparaaniversario = 2 
idadeprevista = idade + 1

print("Idade Prevista para aniversário em dois meses:", idadeprevista)

# 5. Mensagens: Finalmente, usando a formatação de strings em Python, imprima as seguintes mensagens:
# Uma saudação com seu nome.
# O ano em que você nasceu.
# Sua idade prevista daqui a dois meses.

print("Olá mundo, me chamo Fabiana e só quero dar uma vida estável e feliz para minha família.")
print("Eu nasci em", anonascimento)
print("Faço aniversário daqui a dois meses,",idadeprevista, "anos")