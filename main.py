from argparse import ArgumentParser as ps
from comandos import Comandos as co
def main():
    parser = ps(
        prog='Gerenciador de Tarefas',
        description='Gerencia suas tarefas '
        )
    
    parser.add_argument('-add','--adicionar')

    parser.add_argument(
        '-at', '--atualizar',
        nargs=2,
        metavar=('ID', 'STATUS'),
        choices=[None,'andamento','nao_comecada','concluida']
        )

    parser.add_argument('-ex','--excluir')

    parser.add_argument('-lc','--listar_concluidas',action='store_true')

    parser.add_argument('-ln','--listar_n_comecadas',action='store_true')

    parser.add_argument('-lt','--listar_todas',action='store_true')

    parser.add_argument('-la','--listar_andamento',action='store_true')

    args = parser.parse_args()
    gerenciador = co()

    if not any(vars(args).values()):
        parser.print_help()

    if args.adicionar:
        gerenciador.adicionar(args.adicionar)
    
    if args.atualizar:
        idx = int(args.atualizar[0])
        status = args.atualizar[1]
        gerenciador.atualizar(idx, status)
    
    if args.excluir:
        gerenciador.excluir(int(args.excluir))

    if args.listar_concluidas:
        gerenciador.listar_concluidas()

    if args.listar_n_comecadas:
        gerenciador.listar_n_comecadas()
    
    if args.listar_todas:
        gerenciador.listar_todas()
    
    if args.listar_andamento:
        gerenciador.listar_andamento()
    
    
    
if __name__ == "__main__":
    main()
    