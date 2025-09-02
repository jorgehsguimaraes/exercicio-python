#informações.
nome = input("Digite seu nome:")
print(f"Olá {nome} Bem-vindo ao primeiro projeto no python")
idade = input("Digite sua idade:")
email = input("Digite seu email:")
matricula = input("Digite sua matricula:")
escola = input("Digite o nome da sua escola:")

#digitar a nota.
Nota_1 = int(input("Digite a primeira nota:"))
Nota_2 = int(input("Digite a segunda nota:"))
Nota_3 = int(input("Digite a terceira nota:"))
Nota_4 = int(input("Digite a quarta nota:"))

#condição para a aprovação do aluno.
media = (Nota_1+Nota_2+Nota_3+Nota_4)/4

#se a nota for maior ou igual a 6 aprovado ou se nao for reprovado. 
if media >=6:
    situacao = "Aprovado"
else:
    situacao = "Reprovado"

#mostra as informações e, media e se foi aprovado ou não.
print(f"{nome},{idade},{email},{matricula},{escola}. {nome} A sua média é: {media}")
print(f"Você está {situacao}")

