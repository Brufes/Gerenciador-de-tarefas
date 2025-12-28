from argparse import ArgumentParser as ps
from comandos import Comandos as co

parser = ps(prog='Gerenciador de Tarefas',description='Gerencia suas tarefas ')
parser.add_argument('-add','--adicionar')
parser.add_argument('-at','--atualizar')
parser.add_argument('-ex','--excluir')
parser.add_argument('-lcomplet','--listar_concluidas')
parser.add_argument('-lAcomecar','--listar_n_comecadas')
parser.add_argument('-ltodas','--listar_todas')
parser.add_argument('-landa','--listar_andamento')
args = parser.parse_args()