# hyrule-dev
🗡️ Hyrule Dev — Missão 1: O Grande Planalto
Versão: v0.1 — O Despertar

📖 Sobre o projeto
O Hyrule Dev é um projeto de aprendizado de programação inspirado no universo de The Legend of Zelda.

Na primeira missão, O Grande Planalto, desenvolvi um pequeno sistema em Python para representar o personagem Link, gerenciar seu inventário, recuperar corações e preparar receitas utilizando ingredientes.

O objetivo é praticar os fundamentos da linguagem Python por meio de um projeto prático.

🎯 Conceitos estudados
Variáveis
Listas
Dicionários
Condicionais (if/else)
Funções (def)
Exibição de informações (print)
Tuplas
Manipulação de listas e dicionários
⚔️ Funcionalidades
Cadastro das informações do Link.
Gerenciamento de itens do inventário.
Consumo de alimentos para recuperar corações.
Verificação da existência de itens.
Combinação de ingredientes para preparar receitas.
Identificação de combinações desconhecidas como “Comida Duvidosa”.
💻 Tecnologias utilizadas
Python 3
Visual Studio Code
Git e GitHub
▶️ Como executar
Tenha o Python 3 instalado.
Clone o repositório:
Entre na pasta do projeto:
Execute o programa:
python missao1_python.py
📂 Estrutura do projeto
hyrule-dev/
│
├── missao1_python.py
└── README.md
🚀 Próximos passos
Aprimorar o sistema de inventário.
Desenvolver novas receitas.
Avançar para a Missão 2: Compêndio Sheikah (Banco de Dados).
“Toda grande jornada começa com o primeiro passo.”

Projeto desenvolvido como parte da minha jornada de aprendizado em programação
Missão 2 — Banco de Dados SQLite com Python

Objetivo

Desenvolver um banco de dados utilizando SQLite e Python, aplicando conceitos de criação de tabelas, inserção, consulta e contagem de registros.

O projeto utiliza o universo de The Legend of Zelda: Breath of the Wild (BOTW) como tema para organizar informações sobre itens e santuários encontrados no jogo.

Tecnologias utilizadas

* Python
* SQLite3
* SQL

Desenvolvimento

1. Criação do banco de dados

Foi criado o banco de dados compendio.db utilizando a biblioteca sqlite3 do Python.

2. Criação das tabelas

Foram criadas duas tabelas:

Tabela: itens

Armazena informações sobre os itens do jogo, contendo:

* id
* nome
* categoria
* regiao
* descricao

Tabela: santuarios

Armazena informações sobre os santuários, contendo:

* id
* nome
* regiao
* concluido

3. Cadastro de itens

Foram cadastrados 10 itens do jogo, organizados em categorias como equipamentos, materiais e monstros.

4. Cadastro de santuários

Foram cadastrados 4 santuários da região de Great Plateau, utilizando os campos nome, região e situação de conclusão.

5. Consultas SQL

Foram realizadas consultas utilizando:

* SELECT: selecionar informações das tabelas.
* WHERE: filtrar registros conforme uma condição.
* executemany(): inserir vários registros de uma vez.
* COUNT(*): contar a quantidade de registros que atendem a uma condição.

Também foi realizada uma consulta para identificar os santuários concluídos.

Resultado

O banco de dados foi criado e recebeu os registros de itens e santuários.

As consultas permitiram visualizar os monstros cadastrados e identificar os santuários marcados como concluídos.

Conclusão

A missão permitiu praticar os fundamentos de integração entre Python e SQLite, compreendendo como criar e organizar tabelas, inserir informações e realizar consultas SQL.

O projeto também reforçou o uso de operações básicas de banco de dados em uma aplicação prática.