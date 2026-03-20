#1
'''
with open('teste1.txt', 'w', encoding='utf-8') as arquivo:
    arquivo.write("Banana\n")
    arquivo.write("Jaca\n")
    arquivo.write("Abroba\n")
    arquivo.write("Mangostão\n")
    arquivo.write("Mexirica\n")

with open('teste1.txt', 'r', encoding='utf-8') as arquivo:
    teste=arquivo.read()
    print(teste)
'''
#2

""""
arquivo_lista = "compras.txt"

print("Digite os itens da sua lista de compras. Digite 'sair' para finalizar.")
with open(arquivo_lista, 'w', encoding='utf-8') as arquivo:
    while True:
        item = input("Item: ")
        if item.lower() == 'sair':
            break
        arquivo.write(item + '\n')

print("\n Lista de Compras Finalizada")

print("Conteúdo do arquivo compras.txt:")
with open(arquivo_lista, 'r', encoding='utf-8') as arquivo:
    conteudo = arquivo.read()
    print(conteudo)

print("-----------------------------------")
"""
#3
from datetime import datetime
agora = datetime.now().strftime('%d/%m/%Y %H:%M&')

anotação = open('anotação.txt', 'a', encoding='utf-8')

anotaçãoTexto = input('Digite a anotação:')
anotação.write(anotaçãoTexto)

anotação.close()



