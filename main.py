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

def concTask(idParam):
    cur.execute("SELECT titulo FROM tarefas WHERE id = ?", (idParam,))
    tarefas = cur.fetchone()

    if tarefas is None:
        print("sem tarefas disponíveis no banco")
        return


    tituloGuard = tarefas[0]
    concAccept = str(input(f"Quer concluir a tarefa {tituloGuard}? (s/n): ")).strip().lower()
    if concAccept == "s":
        cur.execute("UPDATE tarefas SET concluido = 1 WHERE id =?", (idParam,))
        con.commit()


def delTask(idParam):
    cur.execute("SELECT titulo FROM tarefas WHERE id = ?", (idParam,))
    tarefas = cur.fetchone()

    if tarefas is None:
        print("sem tarefas disponíveis no banco")
        return

    tituloGuard = tarefas[0]
    delAccept = str(input(f"Quer deletar a tarefa {tituloGuard}? (s/n): ")).strip().lower()
    if delAccept == "s":
        cur.execute("DELETE FROM tarefas WHERE id =?", (idParam,))
        con.commit()
        print("Tarefa Deletada com sucesso!")

## a,b,c,d etc etc são as ordens dos inputs
def main():
    while True:
        print("=== G E R E N C I A D O R _ D E _ T A R E F A S ===")
        a = int(input("1. Adicionar tarefa \n" "2. Concluir Tarefa\n" "3. Listar tarefas \n" "4. Deletar tarefa \n" "0. Fechar \n" "Digite aqui: "))
        ## a = menu principal

        if a == 1:
            addTask()
        elif a == 2:
            b = int(input("Insira o ID da tarefa para concluir: "))
            concTask(b)
            listTask()
        elif a == 3:
            listTask()
        elif a == 4:
            c = int(input("Insira o ID da tarefa que quer DELETAR: "))
            delTask(c)
            listTask()
        elif a == 0:
            break
        else:
            print("Comando não encontrado")


if __name__ == "__main__":
    main()