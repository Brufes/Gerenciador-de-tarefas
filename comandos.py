from pathlib import Path 
import json 
from datetime import datetime as dt
class Comandos:
    def __init__(self,):
        self.arquivo = Path('tarefa.json')
        self.status_andamento = 'andamento'
        self.status_nao_comecada = 'nao_comecada'
        self.status_concluido = 'concluida'
    
    def adicionar(self,nome):

        
        if self.arquivo.exists():

            conteudo =self.arquivo.read_text(encoding="utf-8")
            tarefas = json.loads(conteudo)
               
        else:

            tarefas = []

        tarefa = {
            'tarefa':nome,
            'status':self.status_nao_comecada,
            'data_criacao': dt.now().strftime("%d/%m/%Y %H:%M"),
            'id':self.gerar_id(tarefas)
            }
    
        tarefas.append(tarefa)
        self.salvar(tarefas)

    def atualizar(self,idx,novo_status):
        
        tarefas = self.verificar_tarefas()

        if novo_status not in {
            self.status_nao_comecada,
            self.status_andamento,
            self.status_concluido
        }:
            print("❌ Status inválido")
            return

        for i,tarefa in enumerate(tarefas):
            if tarefa.get("id") == idx:

                tarefa["status"] = novo_status
                self.salvar(tarefas)
                print("✅ Tarefa atualizada com sucesso")
                return
            
        print("❌ Não existe tarefa com esse ID")

    def excluir(self,idx):
        tarefas = self.verificar_tarefas()

        if not tarefas:
            return

        for i,tarefa in enumerate(tarefas):
            if tarefa.get("id") == idx:

                del tarefas[i]

                self.salvar(tarefas)

                print('✅ Tarefa excluída com sucesso')
                return

        print('❌ Não existe tarefa com esse ID')

    def listar_concluidas(self):

        tarefas = self.verificar_tarefas()

        encontrou = False

        for tarefa in  tarefas:

            if tarefa.get("status") == self.status_concluido:

                encontrou = True

                print(f'\n📌  tarefa {tarefa.get("id")}')
                print(f'\n🕰️ Criado em: {tarefa.get("data_criacao")}')
                print("✅ Tarefa concluída:", tarefa.get("tarefa"))
                print(f'Status: {tarefa.get("status")}')

        if not encontrou:

            print('Nao encontrada as tarefas')

    def listar_n_comecadas(self):

        tarefas = self.verificar_tarefas()

        if not tarefas:
            return
        encontrou = False

        for tarefa in tarefas:

            if tarefa.get("status") == self.status_nao_comecada:

                encontrou = True

                print(f'\n📌  tarefa {tarefa.get("id")}')
                print(f'\n🕰️ Criado em: {tarefa.get("data_criacao")}')
                print(f'❌ Tarefa não começada: {tarefa.get("tarefa")}')
                print(f'Status: {tarefa.get("status")}')
        
        if not encontrou:
            print('Nao encontrada as tarefas')
        
    def listar_todas(self):

        tarefas = self.verificar_tarefas()

        if not tarefas:
            print("📭 Nenhuma tarefa cadastrada")
            return

        for tarefa in tarefas:

            print(f'\n📌  tarefa {tarefa.get("id")}')
            print(f'🕰️  Criado em: {tarefa.get("data_criacao")}')
            print(f'📄 Tarefa: {tarefa.get("tarefa")}')
            print(f'Status: {tarefa.get("status")}')
                
    def listar_andamento(self):

        tarefas = self.verificar_tarefas()

        encontrou = False
        for tarefa in tarefas:

            if tarefa.get("status") == self.status_andamento:
                
                encontrou = True

                print(f'\n📌  tarefa {tarefa.get("id")}')
                print(f'\n🕰️ Criado em: {tarefa.get("data_criacao")}')
                print(f' 🔋Tarefa está em andamento: {tarefa.get("tarefa")}')
                print(f'Status: {tarefa.get("status")}')

        if not encontrou:
            print('Nao encontrada as tarefas')

    def verificar_tarefas(self):

        if not self.arquivo.exists():
            print('O caminho nao existe ')

            return []
            
        conteudo = self.arquivo.read_text(encoding="utf-8")
        tarefas = json.loads(conteudo)   
        
        return tarefas
    
    def gerar_id(self,tarefas):
        if not tarefas:

            return 1
        
        return max(tarefa['id'] for tarefa in tarefas) +1

    def salvar(self, tarefas):
        self.arquivo.write_text(
        json.dumps(tarefas, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )
