print("funcionando")
print("hoje nao deu pra mexer no projeto")
import sqlite3 

con = sqlite3.connect("banco.db")
cur = con.cursor()

cur.execute("CREATE TABLE tarefas(id, titulo, concluida)")
