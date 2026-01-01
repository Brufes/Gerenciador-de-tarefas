# 📋 Gerenciador de Tarefas (CLI)

Um gerenciador de tarefas simples desenvolvido em **Python**, executado via **linha de comando (CLI)**.  
Permite adicionar, listar, atualizar e excluir tarefas, salvando os dados em arquivo local.

---

## 🚀 Funcionalidades

- ➕ Adicionar tarefas
- 🔄 Atualizar status da tarefa
- ❌ Excluir tarefas
- 📄 Listar todas as tarefas
- ⏳ Listar tarefas não começadas
- 🔧 Listar tarefas em andamento
- ✅ Listar tarefas concluídas

---

## 🛠 Tecnologias utilizadas

- Python 3.10+
- argparse
- JSON (armazenamento de dados)
- pathlib

---

## 📂 Estrutura do projeto
Gerenciador-de-Tarefas/
│
├── main.py # Arquivo principal (CLI)
├── comandos.py # Lógica do sistema
├── tarefas.json # Arquivo de dados (gerado automaticamente)
├── README.md # Documentação
└── venv/ # Ambiente virtual (opcional)


3️⃣ Executar o programa

python main.py

🧾 Comandos disponíveis
➕ Adicionar tarefa
python main.py -add "Estudar Python"

🔄 Atualizar status da tarefa
python main.py -at 1 --status andamento


Status disponíveis:

nao_comecada

andamento

concluida

❌ Excluir tarefa
python main.py -ex 1

📄 Listar tarefas

Todas

python main.py -lt


Não começadas

python main.py -ln


Em andamento

python main.py -la


Concluídas

python main.py -lc

📌 Observações

O arquivo tarefas.json é criado automaticamente

Cada tarefa possui:

ID

Nome

Status

Data de criação


