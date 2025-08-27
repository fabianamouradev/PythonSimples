# PythonSimples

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