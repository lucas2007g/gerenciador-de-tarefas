print("funcionando")
print("hoje nao deu pra mexer no projeto")
import sqlite3 

con = sqlite3.connect("banco.db")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS tarefas(id INTEGER PRIMARY KEY,
titulo TEXT NOT NULL, concluido INTEGER NOT NULL DEFAULT 0)""")

def addTask():
    tituloTask = str(input("Digite sua tarefa: ")).strip()
    cur.execute("INSERT INTO tarefas(titulo) VALUES (?)", (tituloTask,))
    con.commit()


def listTask():
    cur.execute("SELECT id, titulo, concluido FROM tarefas ORDER BY id")
    tarefas = cur.fetchall()

    if not tarefas:
        print("sem tarefas disponíveis no banco")
        return

    for idtask, titulo, concluido in tarefas:
        status = "[x]" if concluido else "[ ]"
        print(f"{idtask}, {titulo}, {status}")

addTask()
listTask()

