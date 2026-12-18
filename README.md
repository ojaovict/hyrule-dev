# 🗡️ Hyrule Dev — Jornada de Programação

**Versão:** v0.4 — Os Santuários (API REST)

## 📖 Sobre o projeto

O **Hyrule Dev** é um projeto de aprendizado de programação inspirado no universo de *The Legend of Zelda: Breath of the Wild*. O objetivo é praticar diferentes tecnologias e fundamentos de desenvolvimento por meio de missões práticas e temáticas, evoluindo de scripts básicos até uma aplicação web completa conectada a banco de dados e API.

---

## ⚔️ Missão 1: O Grande Planalto (Python)

Na primeira missão, desenvolvi um sistema em Python para representar o personagem Link, gerenciar seu inventário, recuperar corações e preparar receitas utilizando ingredientes.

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

## 🗼 Missão 3: A Torre Sheikah (HTML5 e CSS3)

Na terceira missão, desenvolvi a interface visual do **Compêndio de Hyrule**, criando uma página web estática e temática para exibir os elementos do jogo organizados em cartões por categoria.

### 🎯 Conceitos estudados
* Estruturação semântica de documentos HTML5.
* Uso de classes e identificadores (`id`) para organização e estilização.
* Estilização com CSS3 (cores, bordas, cantos arredondados e espaçamentos).
* Criação de menu de navegação interno com links âncora.

### 🎨 Personalização e Funcionalidades
* **Menu de navegação:** links diretos para as seções **Monstros**, **Materiais** e **Armas**.
* **Visual Sheikah:** fundo azul-escuro (`#0b1d2a`), cartões em azul (`#112636`) e bordas coloridas por categoria:
  * 🔴 **Monstros:** Hinox, Lynel e Guardian Stalker.
  * 🟢 **Materiais:** Hearty Durian e Silent Princess.
  * 🔵 **Armas:** Master Sword e Savage Lynel Sword.

---

## 🏛️ Missão 4: Os Santuários (API com Flask e SQLite)

Na quarta missão, desenvolvi uma API REST para o **Compêndio de Hyrule**, conectando o banco de dados SQLite da Missão 2 a um servidor Python com Flask para disponibilizar os dados em formato JSON.

### 🎯 Conceitos estudados
* Funcionamento de servidores web, rotas e endpoints.
* Requisições HTTP (`GET`) e respostas no formato `JSON` (`jsonify`).
* Uso de `sqlite3.Row` (`row_factory`) para converter registros em dicionários Python.
* Tratamento de erros e códigos de status HTTP (`200 OK` e `404 Not Found`).

### ⚙️ Endpoints da API

| Método | Endpoint | Descrição / Resultado esperado |
| :--- | :--- | :--- |
| `GET` | `/api/itens` | Lista todos os itens cadastrados no banco de dados. |
| `GET` | `/api/itens/<categoria>` | Filtra e lista os itens de uma categoria específica (ex: `/api/itens/Monstros`). |
| `GET` | `/api/item/<item_id>` | Retorna um único item pelo ID (ex: `/api/item/1`) ou erro `404` se não existir (ex: `/api/item/999`). |

---

## 💻 Tecnologias utilizadas

* **Linguagens:** Python 3, SQL, HTML5, CSS3
* **Frameworks e Bibliotecas:** Flask, `sqlite3`
* **Ferramentas:** Visual Studio Code, Git e GitHub

## ▶️ Como executar

1. Certifique-se de ter o **Python 3** instalado em sua máquina.
2. Clone o repositório e acesse a pasta do projeto:
   ```bash
   git clone https://github.com
   cd hyrule-dev
   ```
3. Instale o Flask (necessário para a Missão 4):
   ```bash
   pip install flask
   ```
4. Execute os scripts ou inicie o servidor da API:
   ```bash
   # Scripts das missões 1 e 2
   python missao1_python.py
   python missao2_sqlite.py

   # Servidor da API (Missão 4)
   python app.py
   ```
5. Para visualizar a interface da **Missão 3**, abra o arquivo `Missao-3/index.html` diretamente no seu navegador.

## 📂 Estrutura do projeto

```text
hyrule-dev/
│
├── Missao-3/
│   ├── index.html
│   ├── style.css
│   └── *.png              # Imagens dos monstros, materiais e armas
│
├── missao1_python.py
├── missao2_sqlite.py
├── app.py
├── compendio.db
└── README.md
```

## 🚀 Próximos passos

* [x] **Missão 1:** Fundamentos de Python (O Grande Planalto).
* [x] **Missão 2:** Persistência de dados com SQLite (Compêndio Sheikah).
* [x] **Missão 3:** Interface visual com HTML5 e CSS3 (A Torre Sheikah).
* [x] **Missão 4:** Criação de API REST com Flask e SQLite (Os Santuários).
* [ ] **Missão 5:** Integrar o front-end (HTML/CSS/JS) para consumir os dados diretamente da API.

---

> *“Toda grande jornada começa com o primeiro passo.”*  
> Projeto desenvolvido como parte da minha jornada de aprendizado em programação.
