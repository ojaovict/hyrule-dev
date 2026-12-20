import sqlite3
import requests

# Lista com 5 itens para buscar na API pública
itens_para_buscar = [
    "white-maned_lynel",
    "guardian_stalker",
    "hearty_durian",
    "silent_princess",
    "master_sword"
]

# Conecta ao banco de dados (e cria a tabela caso ainda não exista)
conexao = sqlite3.connect("compendio.db")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS itens (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        categoria TEXT,
        descricao TEXT
    )
""")

for item_slug in itens_para_buscar:
    url = f"https://api.hyrule-compendium.com/v3/compendium/entry/{item_slug}"
    resposta = requests.get(url)
    
    if resposta.status_code == 200:
        dados = resposta.json()["data"]
        nome = dados["name"]
        categoria = dados["category"]
        descricao = dados["description"]
        imagem = dados["image"]
        
        cursor.execute(
            "INSERT INTO itens (nome, categoria, descricao) VALUES (?, ?, ?)",
            (nome, categoria, descricao)
        )
        print(f"Salvo com sucesso: {nome}")
    else:
        print(f"Erro ao buscar: {item_slug}")

conexao.commit()
conexao.close()
print("Importação concluída!")
