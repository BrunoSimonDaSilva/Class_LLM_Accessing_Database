# Analyzing Data from Database using LLMs

A class on how to use AI (Large Language Models) and databases to generate responses using data from a database. This type of architecture can be used in multiple applications in the world of business.

## Database

The database was created by executing the `Create_Table.py` file inside the `Database` directory and populated by executing `Insert_Data.py` in the same directory. This test uses 3 tables.

## API Key

This code uses Groq for the API. You need to generate an API key at [https://console.groq.com/keys](https://console.groq.com/keys) and save it in the `.env` file.

## Requirements

- Python 3.10+
- SQLAlchemy
- Pandas
- python-dotenv
- llama-index
- groq

## How to Run

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Create your `.env` file with your Groq API key: `GROQ_API_KEY=your_key_here`
4. Execute the database creation scripts in the `Database` directory
5. Run the Jupyter notebook `Projeto.ipynb`

---

# Análise de Dados de Banco de Dados usando LLMs

Uma aula sobre como usar IA (Large Language Models) e bancos de dados para gerar respostas usando dados de um banco de dados. Este tipo de arquitetura pode ser usado em múltiplas aplicações no mundo dos negócios.

## Banco de Dados

O banco de dados foi criado executando o arquivo `Create_Table.py` dentro do diretório `Database` e populado executando `Insert_Data.py` no mesmo diretório. Este teste usa 3 tabelas.

## Chave de API

Este código usa Groq para a API. Você precisa gerar uma chave de API em [https://console.groq.com/keys](https://console.groq.com/keys) e salvá-la no arquivo `.env`.

## Requisitos

- Python 3.10+
- SQLAlchemy
- Pandas
- python-dotenv
- llama-index
- groq

## Como Executar

1. Clone o repositório
2. Instale as dependências: `pip install -r requirements.txt`
3. Crie seu arquivo `.env` com sua chave de API Groq: `GROQ_API_KEY=sua_chave_aqui`
4. Execute os scripts de criação do banco de dados no diretório `Database`
5. Execute o notebook Jupyter `Projeto.ipynb`