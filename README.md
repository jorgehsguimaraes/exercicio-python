🐍 Projeto Python - Cálculo de Média Escolar

Este projeto é um script simples em Python que coleta informações pessoais e notas de um aluno, calcula a média das notas e determina se o aluno está aprovado ou reprovado.

✨ Funcionalidades

✅ Coleta informações do aluno (nome, idade, e-mail, matrícula, escola)
📝 Recebe 4 notas do aluno
📊 Calcula a média das notas
✅ Verifica se o aluno foi aprovado ou reprovado
📢 Exibe o resultado com todas as informações inseridas

🧰 Tecnologias Utilizadas

Python 3.x

🧠 Como Funciona
📌 Estrutura do Código
# Entrada de dados
nome = input("Digite seu nome:")
idade = input("Digite sua idade:")
e_mail = input("Digite seu e-mail:")
matricula = input("Digite sua matrícula:")
escola = input("Digite o nome da sua escola:")


Coletamos os dados básicos do aluno.

# Entrada das notas
Nota_1 = int(input("Digite a primeira nota:"))
Nota_2 = int(input("Digite a segunda nota:"))
Nota_3 = int(input("Digite a terceira nota:"))
Nota_4 = int(input("Digite a quarta nota:"))


O aluno informa suas 4 notas. Elas são convertidas para inteiro.

# Cálculo da média
média = (Nota_1 + Nota_2 + Nota_3 + Nota_4) / 4


Calculamos a média das quatro notas.

# Verificação da aprovação
if média >= 6:
    situação = "Aprovado"
else:
    situação = "Reprovado"


A média é comparada com o valor mínimo de 6. Se for igual ou maior, o aluno é aprovado.

# Exibição do resultado final
print(f"{nome},{idade},{e_mail},{matricula},{escola}. {nome} A sua média é:{média}")
print(f"Você está {situação}")


O programa exibe todas as informações coletadas e o status final (aprovado ou reprovado).

📌 Exemplo de Execução
Digite seu nome: Ana
Digite sua idade: 17
Digite seu e-mail: ana@email.com
Digite sua matrícula: 12345
Digite o nome da sua escola: Escola XPTO

Digite a primeira nota: 7
Digite a segunda nota: 8
Digite a terceira nota: 6
Digite a quarta nota: 9

Ana,17,ana@email.com,12345,Escola XPTO. Ana A sua média é:7.5  
Você está Aprovado

🚀 Como Executar

Certifique-se de ter o Python instalado.

Baixe ou clone este repositório:

git clone https://github.com/seu-usuario/seu-repositorio.git


Execute o script:

python main.py

📄 Licença

Este projeto está sob a licença MIT.
Sinta-se à vontade para usar e modificar!
