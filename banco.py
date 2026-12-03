import sqlite3

def criar_tabela():
    conn = sqlite3.connect("tarefas.db")
    with conn:
        conn.execute("""Create table IF NOT EXISTS tarefas(
        id INTEGER PRIMARY KEY,
        titulo Varchar(100) NOT NULL,
        concluida INT DEFAULT 0)""")
    conn.close()

def adicionar(titulo):
    conn = sqlite3.connect("tarefas.db")
    with conn:
        conn.execute("INSERT INTO tarefas (titulo) VALUES (?)", (titulo,))
    conn.close()

def listar():
    conn = sqlite3.connect("tarefas.db")
    resultado = conn.execute("SELECT id,titulo,concluida FROM tarefas ORDER BY id").fetchall()
    conn.close()
    return resultado

def excluir(idt):
    conn = sqlite3.connect("tarefas.db")
    with conn:
        conn.execute("DELETE FROM tarefas WHERE id = ?", (idt,))
    conn.close()

def concluido(idt):
    conn = sqlite3.connect("tarefas.db")
    with conn:
        conn.execute("UPDATE tarefas SET concluida = 1 WHERE id = ?", (idt,))
    conn.close()

def ler_inteiro(pergunta):
    while True:
        try:
            numero = int(input(pergunta).strip())
        except ValueError:
            print("Digite um valor inteiro!")
        else:
            return numero

def ler_posicao(posicao):
    tarefas = listar()
    if 1<= posicao <= len(tarefas):
        tarefa = tarefas[posicao - 1]
        return tarefa[0]
    return None