import sqlite3

# Conexão com o banco
conn = sqlite3.connect("escola.db")
cursor = conn.cursor()

# # 1 - CREATE: Criação das tabelas
# cursor.execute("""
# CREATE TABLE IF NOT EXISTS alunos(
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     nome TEXT NOT NULL,
#     idade INTEGER,
#     email TEXT NOT NULL
# )
# """)



# Inserir um aluno
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Ana Luiza Castilho", 15, "analuiza@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Carlos Santos", 17, "carlosantos@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Bruna Oliveira", 16, "brunaoliveira@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Roberto Lima", 17, "robertolima@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Aline Barros", 18, "alinebarros@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Roberto Carlos", 16, "robertocarlos@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Marcela Lima", 16, "marcelalima@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Carlos Eduardo", 18, "carloseduardo@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Maria Luiza", 15, "marialuiza@email.com"))
# cursor.execute("INSERT INTO alunos (nome, idade, email) VALUES (?, ?, ?)",("Mario Santos", 17, "mariosantos@email.com"))



#UPDATE atualizar registros
# cursor.execute("UPDATE alunos SET nome = 'Mario Santos' WHERE id = 10")
# cursor.execute("UPDATE alunos SET nome = 'Bruna Oliveira' WHERE id = 2")

# SELECT: Listar todos
# cursor.execute("SELECT * FROM alunos")
# print(cursor.fetchall())

#Buscar por id
# cursor.execute("SELECT * FROM alunos WHERE id = 4")
# print(cursor.fetchall())


#DELETE: Remover registro
# cursor.execute("DELETE FROM alunos WHERE id = 4")


# Salvar mudanças    
conn.commit()
conn.close()