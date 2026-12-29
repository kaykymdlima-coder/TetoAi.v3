
import json

with open("comandos.json", encoding="utf-8") as arquivo:
    comandos = json.load(arquivo)

def salvar():
    with open("comandos.json", "w", encoding="utf-8") as arquivo:
        json.dump(comandos, arquivo, indent=2, ensure_ascii=False)

def buscar(frase):
    return comandos.get(frase, "Comando não encontrado")

def listar():
    print("Lista de Comandos:")
    for comando in comandos:
        print(f"- {comando}")

def add_comando():
    novocomando = input("Digita o novo comando ai: ").lower().strip()
    if novocomando in comandos:
        print("Comando repetido!")
    else:
        funcao = input("Digita a função do novo comando: ").strip()
        comandos[novocomando] = funcao
        salvar()

def rmv_comando():
    rmvcomando = input("Qual comando remover?: ").lower().strip()
    if rmvcomando not in comandos:
        print("Comando não existe btl")
    else:
        del comandos[rmvcomando]
        salvar()
        print("Comando removido com sucesso!")

while True: 
    frase = input("Comando:").lower().strip()
    if frase == "exit":
        print("Salvando e saindo do programa...")
        salvar()
        break
    elif frase == "open list":
        listar()
    elif frase == "add cmd":
        add_comando()
    elif frase == "rmv cmd":
        rmv_comando()
    else:
        print(buscar(frase))


# nome = "teto"
# tempo = "5"
# *if frase == "hello teto":
#    print(f"{nome} ouvindo por {tempo} segundos.")
#    frase2 = input("Qual comando?:")
 #   if frase2 == "Open steam":
  #      print("steam aberto")
   # else:
    #    print("nao encontrado")
#
#else: print("Não entendi sua fala")*/