
import json
import shlex
import subprocess
import webbrowser

# Carrega os arquivos Json
with open("comandos.json", encoding="utf-8") as arquivo:
    comandos = json.load(arquivo)


# Funções
def salvar():
    with open("comandos.json", "w", encoding="utf-8") as arquivo:
        json.dump(comandos, arquivo, indent=2, ensure_ascii=False)

def listar():
    print("Lista de Comandos:")
    for comando in comandos:
        print(f"- {comando}")

def add_comando():
    novocomando = input("Digita o novo comando ai: ").lower().strip()
    if novocomando in comandos:
        print("Comando repetido!")
    else:
        tipo = input("Digita o TIPO do novo comando: ").strip()
        acao  = input("Digita a AÇÃO do novo comando: ").strip()
        comandos[novocomando] = {"tipo": tipo, "alvo": acao, "ativo": True}
        salvar()

def rmv_comando():
    rmvcomando = input("Qual comando remover?: ").lower().strip()
    if rmvcomando not in comandos:
        print("Comando não existe btl")
    else:
        del comandos[rmvcomando]
        salvar()
        print("Comando removido com sucesso!")

def alt_comando():
    altcomando = input("Qual comando deseja alterar?: ").lower().strip()
    if altcomando not in comandos:
        print("Comando não existe btl")
    else:
        opcao = input("Para mudar a função do comando digite 1, digite 2 para o estado do comando: ").strip()
        if opcao == 1:
            acao = input("Digite a nova ação do comando: ").strip()
            comandos[altcomando]["alvo"] = acao
            salvar()
        elif opcao == 2:
            opcaoativo = input("Digite '1' para tivar ou '0' para desativar o comando: ").strip().lower()
            if opcaoativo == "1":
                comandos[altcomando]["ativo"] = True
                salvar()
            else: 
                comandos[altcomando]["ativo"] = False
                salvar()

def executar(funcao):
    comando = comandos.get(funcao)
    if comando is None or comando.get("ativo", False):
        print("Ou o comando não existe ou está desativado! :O")
        return
    if comando["tipo"] == "site":
        webbrowser.open(comando["alvo"])
        return
    if comando["tipo"] == "programa":
        try:
            subprocess.Popen(
                shlex.split(comando["alvo"]),
                stdout = subprocess.DEVNULL,
                stderr = subprocess.DEVNULL,
            )
        except FileNotFoundError:
            print("Ma ou o programa num existe ou sla!")


# Tela seleção de comandos

print("Olá, TetoAIv3 viva e funcionando! >:D")
print("=====================================================================================================================================") 
print("Lista de Ações: exit = Sair; list = Listar Comandos; add cmd = Adicionar omando; rmv cmd = Remover Comando; alt cmd = Alterar Comando")
print("=====================================================================================================================================") 

while True:
    
    cmd = input("Qual o próximo comando:").lower().strip()
    if cmd == "exit":
        print("Salvando e saindo do programa...")
        salvar()
        break
    elif cmd == "list":
        listar()
    elif cmd == "add cmd":
        add_comando()
    elif cmd == "rmv cmd":
        rmv_comando()
    elif cmd == "alt cmd":
        alt_comando()
    else:
        print("Ação não reconhecida, deixa eu te dar uma mão!")
        print("=====================================================================================================================================") 
        print("Lista de Ações: exit = Sair; list = Listar Comandos; add cmd = Adicionar omando; rmv cmd = Remover Comando; alt cmd = Alterar Comando")
        print("=====================================================================================================================================") 
