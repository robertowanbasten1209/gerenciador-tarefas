# Gerenciador de Tarefas

Aplicação para organizar tarefas, com duas formas de uso: um **menu no terminal** e uma **versão web**. Os dados ficam guardados em um banco SQLite local.

![Tela do gerenciador de tarefas](imagens/tela.png)

## Funcionalidades

- Adicionar tarefas
- Listar as tarefas, com status de pendente ou concluída
- Marcar uma tarefa como concluída
- Excluir uma tarefa
- Numeração que se reajusta sozinha quando uma tarefa é excluída
- Tratamento de erros de digitação no menu do terminal
- Mensagem quando não há tarefas cadastradas

## Tecnologias

- Python
- SQLite (módulo `sqlite3`, que já vem com o Python)
- Flask
- HTML e CSS

## Estrutura do projeto

```
gerenciador-tarefas/
├── app.py            # versão web (Flask)
├── main.py           # versão de terminal (menu)
├── banco.py          # funções que acessam o banco de dados
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── imagens/
│   └── tela.png
└── requirements.txt
```

## Como rodar

1. Instale o [Python](https://www.python.org/downloads/).
2. Baixe o projeto e entre na pasta:
   ```
   git clone https://github.com/seu-usuario/gerenciador-tarefas.git
   cd gerenciador-tarefas
   ```

### Versão de terminal

```
python main.py
```

### Versão web

1. Crie e ative um ambiente virtual:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
2. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```
3. Rode o servidor:
   ```
   python app.py
   ```
4. Abra `http://127.0.0.1:5000` no navegador.

O arquivo do banco (`tarefas.db`) é criado automaticamente na primeira execução.

## O que aprendi

- Conexão com banco de dados SQLite e comandos SQL (CREATE, INSERT, SELECT, UPDATE, DELETE)
- Organização do código em arquivos e funções
- Tratamento de erros com `try` e `except`
- Criação de rotas, templates e formulários com Flask
- Estilização com CSS
- Controle de versão com Git e GitHub

## Próximos passos

- Data limite e prioridade nas tarefas
- Publicar o site na internet