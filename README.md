🗡️ Hyrule Dev — Jornada de Programação

Versão atual: v0.5 — A Batalha Contra Ganon

📖 Sobre o projeto

O Hyrule Dev é um projeto de aprendizado de programação inspirado no universo de The Legend of Zelda.

O objetivo é desenvolver habilidades de programação por meio de missões práticas, evoluindo dos fundamentos de Python até a criação de aplicações web com banco de dados, APIs e integração entre diferentes tecnologias.

⸻

⚔️ Missões

🏕️ Missão 1 — O Grande Planalto (Python)

Desenvolvimento de um sistema em Python para representar o personagem Link, gerenciar seu inventário, recuperar corações e preparar receitas.

Conceitos estudados

* Variáveis e tipos de dados.
* Listas, tuplas e dicionários.
* Estruturas condicionais (if e else).
* Funções (def).
* Entrada e saída de dados.
* Manipulação de inventário.

Funcionalidades

* Cadastro das informações de Link.
* Gerenciamento do inventário.
* Consumo de alimentos para recuperar corações.
* Verificação de itens disponíveis.
* Combinação de ingredientes para preparar receitas.
* Identificação de combinações desconhecidas.

⸻

🗄️ Missão 2 — Compêndio Sheikah (SQLite)

Desenvolvimento de um banco de dados utilizando SQLite e Python para armazenar informações sobre itens e santuários de Hyrule.

Conceitos estudados

* Conexão com banco de dados (sqlite3).
* Criação de tabelas (CREATE TABLE).
* Inserção de registros (INSERT).
* Inserção em lote (executemany()).
* Consulta de dados (SELECT).
* Filtragem de registros (WHERE).
* Contagem de registros (COUNT).

Estrutura do banco de dados

Tabela	Descrição
itens	Armazena nome, categoria, região e descrição dos itens.
santuarios	Armazena nome, região e estado de conclusão dos santuários.

Banco de dados: compendio.db

⸻

🗼 Missão 3 — A Torre Sheikah (HTML5 e CSS3)

Desenvolvimento da interface visual do Compêndio de Hyrule, apresentando elementos do jogo organizados em cartões por categoria.

Conceitos estudados

* Estrutura HTML5.
* Estilização com CSS3.
* Classes e identificadores (class e id).
* Imagens e elementos HTML.
* Menu de navegação.
* Links âncora.
* Organização de conteúdo.

Funcionalidades

* Exibição de monstros, materiais e armas.
* Cartões informativos com imagens e descrições.
* Navegação entre categorias.
* Identidade visual inspirada na tecnologia Sheikah.

⸻

🏛️ Missão 4 — Os Santuários (API com Flask)

Criação de uma API REST utilizando Flask, conectando o banco de dados SQLite a um servidor Python.

O objetivo é permitir que outros programas solicitem informações armazenadas no banco de dados e recebam respostas no formato JSON.

Conceitos estudados

* Funcionamento de APIs.
* Servidores, rotas e endpoints.
* Requisições HTTP (GET).
* Respostas JSON (jsonify).
* Integração entre Flask e SQLite.
* Utilização de sqlite3.Row.
* Códigos de status HTTP.

Endpoints

Método	Endpoint	Descrição
GET	/api/itens	Lista todos os itens cadastrados.
GET	/api/itens/<categoria>	Filtra os itens por categoria.

⸻

🐉 Missão 5 — A Batalha Contra Ganon (Juntando Tudo)

Integração das tecnologias desenvolvidas nas missões anteriores, transformando o Compêndio de Hyrule em uma aplicação web dinâmica.

O objetivo é conectar o front-end à API Flask, permitindo que os dados cadastrados no banco sejam exibidos automaticamente na página, além de enriquecer o banco utilizando uma API pública de Zelda.

🎯 Objetivos

* Integrar o front-end com a API Flask.
* Carregar informações automaticamente utilizando JavaScript.
* Utilizar fetch() para realizar requisições HTTP.
* Trabalhar com templates do Flask.
* Consumir uma API externa utilizando Python.
* Utilizar a biblioteca requests.
* Armazenar informações externas no SQLite.

Parte A — Integração do front-end com a API

A página HTML passou a ser carregada pelo Flask utilizando a função render_template().

O arquivo index.html foi transferido para a pasta templates/, permitindo que o servidor disponibilize a página pela rota inicial /.

Também foi utilizado JavaScript com fetch() para consultar automaticamente o endpoint /api/itens.

Os dados recebidos em JSON são percorridos com forEach() e apresentados dinamicamente na página por meio de cartões.

Principais conceitos aplicados:

* render_template() — carregamento de páginas HTML.
* fetch() — consumo da API.
* response.json() — conversão da resposta em JSON.
* forEach() — iteração sobre os registros.
* document.getElementById() — acesso aos elementos HTML.
* innerHTML — inserção dinâmica de conteúdo.

Parte B — Integração com a Hyrule Compendium API

Utilização da Hyrule Compendium API, uma API pública comunitária que disponibiliza informações sobre elementos do universo de Zelda.

A biblioteca requests foi utilizada para realizar requisições HTTP e obter informações externas.

Elementos consultados:

* White-Maned Lynel.
* Guardian Stalker.
* Hearty Durian.
* Silent Princess.
* Master Sword.

As informações recebidas foram processadas em Python e armazenadas no banco de dados SQLite.

Principais conceitos aplicados:

* Consumo de APIs externas.
* Requisições HTTP com requests.get().
* Verificação de respostas com status_code.
* Conversão de respostas com .json().
* Extração de informações de dicionários.
* Inserção de dados no SQLite.
* Persistência de informações externas.

🧠 Aprendizados

Durante esta missão, aprendi a integrar diferentes partes de uma aplicação, conectando o front-end, o back-end e o banco de dados.

Também pratiquei o consumo de APIs externas, compreendendo como obter informações de outros serviços e utilizá-las dentro de um projeto próprio.

🏆 Resultado

O Compêndio de Hyrule evoluiu de uma página estática para uma aplicação web conectada a uma API própria e a uma fonte externa de dados.

Os itens armazenados no banco de dados podem ser disponibilizados automaticamente na interface, sem a necessidade de criar manualmente cada cartão HTML.

⸻

💻 Tecnologias utilizadas

Tecnologia	Aplicação
Python 3	Lógica e integração do sistema
SQLite	Armazenamento de dados
Flask	Servidor web e API REST
HTML5	Estrutura da interface
CSS3	Estilização da página
JavaScript	Integração dinâmica com a API
Requests	Consumo de API externa
JSON	Representação e transferência de dados
Git e GitHub	Versionamento do projeto

⸻

▶️ Como executar o projeto

1. Clonar o repositório

git clone https://github.com/ojaovict/hyrule-dev.git
cd hyrule-dev

2. Instalar as dependências

pip install flask requests

3. Preparar o banco de dados

Execute o script responsável pela criação do banco:

python criar_banco.py

4. Importar dados da API externa

python importar_api.py

5. Iniciar o servidor Flask

python app.py

6. Acessar a aplicação

Abra o navegador e acesse:

http://127.0.0.1:5000/

Para consultar os dados diretamente pela API:

http://127.0.0.1:5000/api/itens

⸻

📂 Estrutura do projeto

hyrule-dev/
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── criar_banco.py
├── importar_api.py
├── compendio.db
└── README.md

⸻

🚀 Progresso da jornada

* [x]	Missão 1: Fundamentos de Python.
* [x]	Missão 2: Banco de dados com SQLite.
* [x]	Missão 3: Interface visual com HTML5 e CSS3.
* [x]	Missão 4: Criação de API REST com Flask.
* [x]	Missão 5: Integração do front-end, API própria e API externa.

⸻

🗡️ Considerações finais

O Hyrule Dev representa minha evolução no aprendizado de programação, colocando em prática conceitos de lógica, banco de dados, desenvolvimento web e integração de sistemas.

Cada missão representa uma nova etapa na construção de conhecimentos e no desenvolvimento de habilidades como programador.

A jornada continua. Que a Triforce esteja com você! 🟡
