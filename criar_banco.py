import sqlite3

conexao = sqlite3.connect("compendio.db")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS itens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    categoria TEXT,
    regiao TEXT,
    descricao TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS santuarios(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    regiao TEXT, 
    concluido TEXT
    )
    """)

itens = [
    ("Arco do Viajante", "equipamentos", "Grande Planalto", "Arco simples utilizado para ataques à distância."),
    ("Espada Enferrujada", "equipamentos", "Grande Planalto", "Espada antiga encontrada em Hyrule."),
    ("Maçã", "materiais", "Grande Planalto", "Fruta que recupera corações."),
    ("Cogumelo Hylian", "materiais", "Florestas", "Ingrediente utilizado em receitas."),
    ("Bokoblin", "monstros", "Grande Planalto", "Monstro comum que costuma andar em grupo."),
    ("Moblin", "monstros", "Grande Planalto", "Inimigo maior e mais forte que o Bokoblin."),
    ("Lizalfos", "monstros", "Necluda", "Criatura ágil que costuma atacar com armas."),
    ("Carne Crua", "materiais", "Grande Planalto", "Ingrediente obtido ao caçar animais."),
    ("Escudo do Viajante", "equipamentos", "Hyrule Central", "Escudo simples para defesa."),
    ("Flor Bomba", "materiais", "Necluda", "Planta explosiva utilizada contra inimigos.")
]
santuarios =  [
    {
        "nome": "Oman Au Shrine",
        "regiao": "Great Plateau",
        "concluido": "sim"
    },
    {
        "nome": "Ja Baij Shrine",
        "regiao": "Great Plateau",
        "concluido": "sim"
    },
    {
        "nome": "Owa Daim Shrine",
        "regiao": "Great Plateau",
        "concluido": "não"
    },
    {
        "nome": "Keh Namut Shrine",
        "regiao": "Great Plateau",
        "concluido": "não"
    }
 
]
cursor.executemany("INSERT INTO santuarios (nome, regiao, concluido) VALUES (:nome, :regiao, :concluido)", 
    santuarios, 
)

cursor.executemany(
    "INSERT INTO itens (nome, categoria, regiao, descricao) VALUES (?, ?, ?, ?)",
    itens,
)
conexao.commit()

for linha in cursor.execute("SELECT nome, regiao FROM itens WHERE categoria = ?", ("monstros",)):
    print(linha)

for linha in cursor.execute("SELECT nome, regiao FROM santuarios WHERE concluido = ?", ("sim",)):
    print(linha)

cursor.execute("""
SELECT COUNT(*) AS concluido
FROM santuarios
WHERE concluido = 'sim';""")
conexao.commit()
conexao.close()