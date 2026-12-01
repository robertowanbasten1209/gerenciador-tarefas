from banco import criar_tabela,adicionar, listar, concluido, excluir, ler_inteiro

def menu():
    while True:
        print("""MENU DE TAREFAS:\nDigite 1 para adicionar\nDigite 2 para listar\nDigite 3 para concluir\nDigite 4 para excluir\nDigite 0 para sair""")
        resposta = ler_inteiro("Sua resposta: ")

        if resposta == 1:
            titulo = input("Titulo: ").strip()
            while True:
                if titulo == '':
                    print("Adicione o nome da tarefa!\n")
                    titulo = input("Titulo: ").strip()
                else:
                    adicionar(titulo)
                    break
            print("Titulo adicionado com sucesso!\n")
        elif resposta == 2:
            tarefas = listar()
            if tarefas:
                for idt, titulo, status in tarefas:
                    if status == 1:
                        status = "concluido"
                    else:
                        status = "pendente"
                    print(f"{idt} - {titulo} x {status}\n")
            else:
                print("Nenhuma tarefa encontrada!\n")
        elif resposta == 3:
            idt = ler_inteiro("ID: ")
            concluido(idt)
            print(f"Tarefa {idt} concluida\n")
        elif resposta == 4:
            idt = ler_inteiro("ID: ")
            excluir(idt)
            print(f"Tarefa {idt} excluida com sucesso!\n")
        elif resposta == 0:
            break
        else:
            print("Resposta inválida\n")

if __name__ == "__main__":
    criar_tabela()
    menu()