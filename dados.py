import json
from datetime import datetime
from pathlib import Path

# Caminho para o arquivo que vai ser usado pelo python
ARQUIVO = Path(__file__). parent / "dados.json"

# Carrefar no json
def load():
    dados = {
        "username":"",
        "total_starts": "0",
        "last_start": "",
        "total_commands": "0",
        "usage": {}, 
    }
    if ARQUIVO.exists():
        dados.update(json.loads(ARQUIVO.read_text(encoding="utf-8")))
    return dados

def save(dados):
    interface = json.dumps(dados, indent=4, ensure_ascii=False)
    ARQUIVO.write_text(interface, encoding="utf-8")

def calc_starttimes():
    dados = load()
    # primeiuro uso da teto
    if not dados["username"]:
        dados["username"] = input("Ô! Pelos baguetes do céu, um novo usuário! Qual é o seu nome?: ").strip()
    dados["total_starts"] = str(int(dados["total_starts"]) + 1)
    dados["last_start"] = datetime.now().isoformat(timespec="seconds")
    save(dados)

def calc_totalcmds(cmd):
    dados = load()
    dados["total_commands"] = str(int(dados["total_commands"]) + 1)
    dados["usage"][cmd] = dados["usage"].get(cmd, 0) + 1
    save(dados)

def calc_usage():
    usage = load()["usage"]
    if not usage:
        return None, None
    maioruso =max(usage, key=usage.get)
    menoruso = min(usage, key=usage.get)
    return "Comando mais Usado: ", maioruso, ". Comando menos Usado: ", menoruso