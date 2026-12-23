
import json

with open("comandos.json", encoding="utf-8") as arquivo:
    comandos = json.load(arquivo)


# with open("comandos.json", "w", encoding="utf-8") as arquivo:
#    json.dump(comandos, arquivo, indent=2, ensure_ascii=False)


def buscar(frase):
    return comandos.get(frase, "Comando não encontrado")

def listar():
    print("Lista de Comandos:")
    for comando in comandos:
        print(f"- {comando}")

while True: 
    frase = input("Comando:").lower().strip()
    if frase == "sair":
        print("Saindo do programa...")
        break
    elif frase == "open list":
        listar()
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