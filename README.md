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
🗼 Missão 3: A Torre Sheikah — HTML e CSS

📖 Sobre a missão

Nesta missão, o objetivo foi desenvolver a interface visual do Compêndio de Hyrule, utilizando HTML e CSS para criar uma página que pode ser acessada por um navegador.

O projeto apresenta informações sobre diferentes elementos do universo de The Legend of Zelda, organizados em cartões separados por categorias.

🎯 Objetivos

* Compreender a estrutura básica de um documento HTML.
* Utilizar títulos, parágrafos, imagens e divisões (div).
* Aplicar classes e identificadores (id) para organizar os elementos.
* Utilizar CSS para personalizar cores, bordas, espaçamentos e aparência.
* Criar um menu de navegação com links para as categorias.

🛠️ Tecnologias utilizadas

* HTML5: estruturação do conteúdo da página.
* CSS3: estilização dos cartões, cores, bordas e elementos visuais.

📚 Funcionalidades desenvolvidas

O Compêndio de Hyrule foi dividido em três categorias:

🔴 Monstros

* Hinox
* Lynel
* Guardian Stalker

🟢 Materiais

* Hearty Durian
* Silent Princess

🔵 Armas

* Master Sword
* Savage Lynel Sword

Cada cartão apresenta informações específicas, como nome, categoria, características, efeitos ou poder de ataque, além de imagens ilustrativas.

🎨 Personalização visual

Foi desenvolvido um visual inspirado na tecnologia Sheikah, utilizando:

* Fundo azul-escuro (#0b1d2a).
* Cartões com fundo azul (#112636).
* Texto em tons claros para facilitar a leitura.
* Bordas de cores diferentes para identificar cada categoria.
* Cantos arredondados e espaçamentos entre os cartões.

🧭 Menu de navegação

Foi criado um menu com três links:

* Monstros
* Materiais
* Armas

Os links permitem navegar pelas respectivas seções do compêndio.

📂 Estrutura do projeto

Missao-3/
│
├── index.html
├── style.css
├── Hinox.png
├── Lynel.png
├── Guardian Stalker.png
├── Hearty Durian.png
├── Silent Princess.png
├── Master Sword.png
└── Savage Lynel Sword.png

🧠 Aprendizados

Durante esta missão, pratiquei a criação de páginas HTML, a organização de conteúdo por categorias e a utilização de CSS para personalizar elementos visuais.

Também aprendi a utilizar classes para aplicar estilos diferentes aos cartões e identificadores para criar pontos de navegação dentro da página.

✅ Resultado

O resultado foi a criação de uma página web temática do Compêndio de Hyrule, contendo sete cartões informativos, três categorias distintas e um menu de navegação.

Missão 3 concluída: a estrutura visual do Compêndio de Hyrule foi desenvolvida com HTML e CSS.
🏛️ Missão 4: Os Santuários — Criando uma API

📖 Sobre a missão

Nesta missão, o objetivo foi desenvolver uma API (Interface de Programação de Aplicações) para o Compêndio de Hyrule, permitindo que outros programas solicitem informações armazenadas no banco de dados e recebam respostas no formato JSON.

A aplicação foi desenvolvida utilizando Python, Flask e SQLite, conectando a API ao banco de dados criado na Missão 2.

🎯 Objetivos

* Compreender o funcionamento de uma API.
* Aprender o conceito de servidor, rota e endpoint.
* Criar rotas para consultar informações do banco de dados.
* Trabalhar com requisições GET.
* Retornar dados no formato JSON.
* Utilizar códigos de status HTTP, como 200 e 404.
* Conectar o Flask ao banco de dados SQLite.

🛠️ Tecnologias utilizadas

* Python: linguagem utilizada no desenvolvimento da aplicação.
* Flask: framework utilizado para criar o servidor e as rotas da API.
* SQLite: banco de dados utilizado para armazenar as informações do Compêndio de Hyrule.
* JSON: formato utilizado para retornar os dados solicitados.

⚙️ Funcionalidades desenvolvidas

A API possui três endpoints principais:

1. Listar todos os itens

Rota: /api/itens

Retorna todos os itens cadastrados na tabela itens do banco de dados.

2. Filtrar itens por categoria

Rota: /api/itens/<categoria>

Permite consultar os itens de uma categoria específica, utilizando o nome da categoria como parâmetro.

3. Buscar item por ID

Rota: /api/item/<item_id>

Permite buscar um único item pelo seu identificador (ID).

Caso o item não exista, a API retorna uma mensagem de erro em JSON acompanhada do código HTTP 404.

🧠 Conceitos aplicados

* API: permite a comunicação entre diferentes programas.
* Servidor: recebe e processa as requisições.
* Rota: endereço utilizado para acessar uma funcionalidade.
* Endpoint: ponto de acesso específico da API.
* GET: método HTTP utilizado para solicitar informações.
* JSON: formato de representação e transmissão dos dados.
* Status 200: indica que a requisição foi realizada com sucesso.
* Status 404: indica que o recurso solicitado não foi encontrado.

🔍 Organização do código

Foi criada a função consultar(), responsável por:

1. Estabelecer conexão com o banco de dados SQLite.
2. Executar comandos SQL.
3. Converter os resultados em dicionários Python.
4. Fechar a conexão com o banco de dados.
5. Retornar os dados para as rotas da API.

Também foi utilizada a biblioteca jsonify do Flask para transformar os resultados em respostas JSON.

🧪 Testes da API

Os endpoints podem ser testados pelo navegador ou por ferramentas de requisições HTTP.

Endpoint	Resultado esperado
/api/itens	Lista todos os itens
/api/itens/Monstros	Lista os itens da categoria Monstros
/api/item/1	Retorna o item com ID 1
/api/item/999	Retorna erro 404 se o item não existir

🧠 Aprendizados

Durante esta missão, pratiquei a criação de uma API utilizando Flask e aprendi como conectar uma aplicação Python a um banco de dados SQLite.

Também compreendi como funcionam as rotas, os endpoints, as requisições GET e as respostas JSON.

Além disso, desenvolvi mecanismos de consulta por categoria e por identificador, incluindo o tratamento de erros quando um item não é encontrado.

✅ Resultado

O resultado foi uma API funcional para o Compêndio de Hyrule, capaz de listar todos os itens, filtrar registros por categoria e consultar itens individualmente pelo ID.

Missão 4 concluída: o Compêndio de Hyrule agora possui uma API para disponibilizar seus dados em JSON.