import sqlite3

conexao = sqlite3.connect("Database/school.db")
cursor = conexao.cursor()

#criar tabela
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Alunos(
        ID_Aluno INTEGER PRIMARY KEY,
        Nome TEXT NOT NULL,
        Email TEXT,
        Rua_Numero TEXT,
        Estado TEXT,
        Nota_Final REAL          
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Professores(
        ID_Professor INTEGER PRIMARY KEY,
        Nome TEXT NOT NULL,
        Data_Admissao TEXT,
        Especialidade TEXT,
        Telefone TEXT,
        Email TEXT,
        Rua TEXT,
        Bairro TEXT,
        Estado TEXT,
        Cidade TEXT          
    )
''')
cursor.execute('''
    CREATE TABLE IF NOT EXISTS Disciplinas(
        ID_Disciplina INTEGER PRIMARY KEY,
        Nome TEXT NOT NULL,
        Descricao TEXT,
        Carga_Horaria TEXT,
        ID_Professor INTEGER,
        FOREIGN KEY (ID_Professor) REFERENCES Professores(ID_Professor)     
    )
''')

conexao.commit()
conexao.close()