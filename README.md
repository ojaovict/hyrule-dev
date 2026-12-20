# 🗡️ Hyrule Dev — Jornada de Programação

![Versão](https://shields.io)
![Python](https://shields.io)
![Flask](https://shields.io)
![SQLite](https://shields.io)

## 📖 Sobre o projeto

O **Hyrule Dev** é um projeto de aprendizado de programação inspirado no universo de *The Legend of Zelda: Breath of the Wild*. O objetivo é desenvolver habilidades técnicas por meio de missões práticas, evoluindo desde os fundamentos de Python até a criação de uma aplicação web completa com banco de dados, API própria e integração com serviços externos.

---

## ⚔️ Missões

### 🏕️ Missão 1 — O Grande Planalto (Python)
Desenvolvimento de um sistema em Python para representar o personagem Link, gerenciar seu inventário, recuperar corações e preparar receitas.

* **Conceitos estudados:** Variáveis e tipos de dados, listas, tuplas, dicionários, estruturas condicionais (`if`/`else`), funções (`def`), entrada/saída de dados e manipulação de inventário.
* **Funcionalidades:**
  * Cadastro das informações de Link e gerenciamento de inventário.
  * Consumo de alimentos para recuperação de corações.
  * Verificação de itens disponíveis e combinação de ingredientes para receitas (incluindo identificação de receitas desconhecidas).

---

### 🗄️ Missão 2 — Compêndio Sheikah (SQLite)
Criação de um banco de dados relacional utilizando SQLite e Python para armazenar informações sobre itens e santuários de Hyrule (`compendio.db`).

* **Conceitos estudados:** Conexão com `sqlite3`, `CREATE TABLE`, `INSERT`, `executemany()`, `SELECT`, `WHERE` e `COUNT`.

#### Estrutura do banco de dados (`compendio.db`)

| Tabela | Descrição |
| :--- | :--- |
| `itens` | Armazena nome, categoria, região e descrição dos itens. |
| `santuarios` | Armazena nome, região e estado de conclusão dos santuários. |

---

### 🗼 Missão 3 — A Torre Sheikah (HTML5 e CSS3)
Desenvolvimento da interface visual do **Compêndio de Hyrule**, organizando os elementos do jogo em cartões estilizados por categoria.

* **Conceitos estudados:** Estrutura semântica HTML5, estilização com CSS3, seletores (`class` e `id`), manipulação de imagens, menu de navegação e links âncora.
* **Funcionalidades:** Exibição de monstros, materiais e armas em cartões informativos com identidade visual inspirada na tecnologia Sheikah.

---

### 🏛️ Missão 4 — Os Santuários (API com Flask)
Criação de uma API REST com Flask conectando o banco de dados SQLite a um servidor Python para disponibilizar dados no formato JSON.

* **Conceitos estudados:** Arquitetura de APIs REST, rotas e endpoints, requisições HTTP (`GET`), respostas JSON (`jsonify`), `sqlite3.Row` e códigos de status HTTP.

#### Endpoints disponíveis

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| `GET` | `/api/itens` | Lista todos os itens cadastrados no banco. |
| `GET` | `/api/itens/<categoria>` | Filtra os itens por categoria específica. |

---

### 🐉 Missão 5 — A Batalha Contra Ganon (Juntando Tudo)
Integração completa das tecnologias das missões anteriores, transformando o Compêndio de Hyrule em uma aplicação web dinâmica alimentada por dados locais e externos.

#### 🎯 Objetivos
* Conectar o front-end à API Flask e carregar os cartões dinamicamente via JavaScript (`fetch()`).
* Consumir dados reais de uma API pública de Zelda com Python e persistir no SQLite.

#### Parte A — Integração do front-end com a API
O arquivo `index.html` foi movido para `templates/` e passou a ser servido pelo Flask via `render_template()`. No navegador, um script JavaScript consome `/api/itens` e monta os cartões na tela automaticamente.
* **Conceitos aplicados:** `render_template()`, `fetch()`, `response.json()`, `forEach()`, `document.getElementById()` e `innerHTML`.

#### Parte B — Integração com a Hyrule Compendium API
Utilização da biblioteca `requests` para consultar a **Hyrule Compendium API** (API pública comunitária) e salvar os registros no SQLite.
* **Elementos consultados:** *White-Maned Lynel*, *Guardian Stalker*, *Hearty Durian*, *Silent Princess* e *Master Sword*.
* **Conceitos aplicados:** `requests.get()`, validação com `status_code`, parsing com `.json()`, extração de dicionários e persistência no SQLite.

> **🧠 Aprendizados:** Integração ponta a ponta entre front-end, back-end e banco de dados, além do consumo e tratamento de APIs externas em Python.
>
> **🏆 Resultado:** O Compêndio evoluiu de uma página estática para uma aplicação web dinâmica, eliminando a necessidade de escrever cartões manualmente no HTML.

---

## 💻 Tecnologias utilizadas

| Tecnologia | Aplicação |
| :--- | :--- |
| **Python 3** | Lógica do sistema e scripts de integração |
| **SQLite** | Banco de dados relacional |
| **Flask** | Servidor web e API REST |
| **HTML5 & CSS3** | Estrutura e estilização da interface |
| **JavaScript** | Consumo da API e renderização dinâmica (`fetch`) |
| **Requests** | Requisições HTTP para API externa |
| **JSON** | Formato de troca de dados |
| **Git & GitHub** | Controle de versão e hospedagem |

---

## ▶️ Como executar o projeto

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/ojaovict/hyrule-dev.git
   cd hyrule-dev
   ```

2. **Instale as dependências:**
   ```bash
   pip install flask requests
   ```

3. **Prepare o banco de dados e importe os itens da API:**
   ```bash
   python criar_banco.py
   python importar_api.py
   ```

4. **Inicie o servidor Flask:**
   ```bash
   python app.py
   ```

5. **Acesse no navegador:**
   * **Interface Web:** `http://127.0.0.1:5000/`
   * **Endpoint JSON:** `http://127.0.0.1:5000/api/itens`

---

## 📂 Estrutura do projeto

```text
hyrule-dev/
├── static/
│   └── style.css        # Estilização temática Sheikah
├── templates/
│   └── index.html       # Página principal renderizada pelo Flask
├── app.py               # Servidor Flask e rotas da API
├── criar_banco.py       # Script de criação das tabelas SQLite
├── importar_api.py      # Script de consumo da Hyrule Compendium API
├── compendio.db         # Banco de dados SQLite
└── README.md            # Documentação do projeto
```

---

## 🚀 Progresso da jornada

- [x] **Missão 1:** Fundamentos de Python
- [x] **Missão 2:** Banco de dados com SQLite
- [x] **Missão 3:** Interface visual com HTML5 e CSS3
- [x] **Missão 4:** Criação de API REST com Flask
- [x] **Missão 5:** Integração do front-end, API própria e API externa

---

## 🗡️ Considerações finais

O **Hyrule Dev** representa minha evolução no aprendizado de programação, unindo lógica, banco de dados, desenvolvimento web e integração de sistemas em um projeto prático.

*A jornada continua. Que a Triforce esteja com você!* 🟡
