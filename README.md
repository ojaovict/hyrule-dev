# 🗡️ Hyrule Dev — Jornada de Programação

**Versão:** v0.2 — O Compêndio Sheikah

## 📖 Sobre o projeto

O **Hyrule Dev** é um projeto de aprendizado de programação inspirado no universo de *The Legend of Zelda: Breath of the Wild*. O objetivo é praticar diferentes tecnologias e fundamentos de desenvolvimento por meio de missões práticas e temáticas.

---

## ⚔️ Missão 1: O Grande Planalto (Python)

Na primeira missão, desenvolvi um pequeno sistema em Python para representar o personagem Link, gerenciar seu inventário, recuperar corações e preparar receitas utilizando ingredientes.

### 🎯 Conceitos estudados
* Variáveis e tipos básicos
* Listas e Tuplas
* Dicionários (criação e manipulação)
* Estruturas condicionais (`if`/`else`)
* Funções (`def`)
* Entrada e saída de dados (`print`)

### ✨ Funcionalidades
* Cadastro das informações do Link.
* Gerenciamento de itens do inventário.
* Consumo de alimentos para recuperar corações.
* Verificação da existência de itens antes de usá-los.
* Combinação de ingredientes para preparar receitas.
* Identificação de combinações desconhecidas como **“Comida Duvidosa”**.

---

## 🗄️ Missão 2: Compêndio Sheikah (SQLite com Python)

Na segunda missão, desenvolvi um banco de dados utilizando SQLite e Python para organizar informações sobre itens e santuários encontrados no jogo, aplicando conceitos de criação de tabelas, inserção, consulta e contagem de registros.

### 🎯 Conceitos e comandos SQL aplicados
* Criação e conexão de banco de dados (`compendio.db`) com `sqlite3`.
* Estruturação de tabelas (`CREATE TABLE`).
* Inserção em lote com `executemany()`.
* Seleção e filtragem de registros (`SELECT` e `WHERE`).
* Contagem de registros concluídos (`COUNT(*)`).

### 📊 Estrutura do Banco de Dados
* **Tabela `itens`:** armazena 10 itens (equipamentos, materiais e monstros) com os campos `id`, `nome`, `categoria`, `regiao` e `descricao`.
* **Tabela `santuarios`:** armazena 4 santuários da região de *Great Plateau* com os campos `id`, `nome`, `regiao` e `concluido`.

---

## 💻 Tecnologias utilizadas

* Python 3
* SQLite3 & SQL
* Visual Studio Code
* Git e GitHub

## ▶️ Como executar

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone o repositório:
   ```bash
   git clone https://github.com
   ```
3. Entre na pasta do projeto:
   ```bash
   cd hyrule-dev
   ```
4. Execute os scripts das missões:
   ```bash
   python missao1_python.py
   ```

## 📂 Estrutura do projeto

```text
hyrule-dev/
│
├── missao1_python.py
├── missao2_sqlite.py
├── compendio.db
└── README.md
```

## 🚀 Próximos passos

* [x] **Missão 1:** Fundamentos de Python (O Grande Planalto).
* [x] **Missão 2:** Persistência de dados com SQLite (Compêndio Sheikah).
* [ ] Aprimorar o sistema de inventário (limite de slots ou integração direta com o banco de dados).
* [ ] Avançar para a **Missão 3**.

---

> *“Toda grande jornada começa com o primeiro passo.”*  
> Projeto desenvolvido como parte da minha jornada de aprendizado em programação.
