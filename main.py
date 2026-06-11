import datetime
from estoque import GerenciadorEstoque
import arquivos

ARQUIVO_DADOS ="dados_estoque.json"

def obter_int(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida! Digite um número inteiro")

def obter_float(mensagem):
    while True:
        try:
            return float(input(mensagem))
        except ValueError:
            print("Entrada inválida! Digite um número decimal(use ponto).")

def obter_string_nao_vazia(mensagem):
    while True:
        valor=input(mensagem).strip()
        if valor:
            return valor
        print("Este campo não pode ficar vazio.")

def log_operacao(mensagem):
    agora= datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[LOG {agora}] {mensagem}")

def main():
    gerenciador= GerenciadorEstoque()
    
    gerenciador.vetor_nao_ordenado, gerenciador.vetor_ordenado = arquivos.carregar_dados(ARQUIVO_DADOS)
    if gerenciador.vetor_nao_ordenado:
        print(f"{len(gerenciador.vetor_nao_ordenado)} produtos carregados com sucesso do banco de dados!")

    limite_estoque_baixo=5

    while True:
        print("\n" +"="*45)
        print("    SISTEMA DE ESTOQUE e VENDAS       ")
        print("="*45)
        print("1. Cadastrar Produto")
        print("2. Editar Produto")
        print("3. Remover Produto")
        print("4. Buscar Produto por Codigo (Busca Binaria)")
        print("5. Buscar Produto por Nome (Busca linear)")
        print("6. Registrar Venda")
        print("7. Listar Todos os Produtos (ordenados por Código)")
        print("8. Listar Produtos por Categoria")
        print("9. Relatório de Estoque Baixo")
        print("10. Configurar Limite de Alerta de Estoque")
        print("11. Salva e Sair")
        print("="*45)
        
        opcao = obter_int("Escolha uma opção: ")
        print("-"* 45)

        if opcao == 1:
            print("---CADASTRAR PRODUTO ---")
            cod = obter_int("Código unico do produto: ")
            nome = obter_string_nao_vazia("Nome do produto: ")
            cat =obter_string_nao_vazia("Categoria: ")
            while True:
                try:
                    preco =obter_float("Preço: R$ ")
                    qtd=obter_int("Quantidade inicial: ")
                    if gerenciador.cadastrar_produto(cod, nome, cat, preco, qtd):
                        log_operacao(f"Produto {cod} cadastrado.")
                    break
                except ValueError as e:
                    print(f" Erro de validação: {e}. Tente novamente")

        elif opcao == 2:
            print("---EDITAR PRODUTO  ---")
            cod = obter_int("Digite o codigo do produto que deseja editar: ")
            idx = gerenciador.busca_binaria(cod)
            if idx==-1:
                print("Produto não encontrado!")
                continue
            
            nome = obter_string_nao_vazia("Novo Nome: ")
            cat= obter_string_nao_vazia("Nova Categoria: ")
            while True:
                try:
                    preco = obter_float("Novo Preço: R$ ")
                    qtd = obter_int("Nova Quantidade: ")
                    if gerenciador.editar_produto(cod, nome, preco, qtd, cat):
                        log_operacao(f"Produto {cod} editado.")
                    break
                except ValueError as e:
                    print(f" Erro de validação: {e}. Tente novamente.")

        elif opcao == 3:
            print("--- REMOVER PRODUTO ---")
            cod= obter_int("Digite o código do produto para remover: ")
            if gerenciador.remover_produto(cod):
                log_operacao(f"Produto {cod} removido.")

        elif opcao ==4:
            print("--- BUSCA BINÁRIA (POR CODIGO) ---")
            cod = obter_int("Digite o código procurado: ")
            idx = gerenciador.busca_binaria(cod)
            if idx !=-1:
                print("🔍 Produto Encontrado:")
                print(gerenciador.vetor_ordenado[idx])
            else:
                print(" Produto não localizado com este código.")

        elif opcao== 5:
            print("--- BUSCA LINEAR (POR NOME)--- ")
            nome =obter_string_nao_vazia("Digite o termo ou nome para buscar: ")
            resultados = gerenciador.busca_linear_por_nome(nome)
            if resultados:
                print(f"🔍 {len(resultados)} produto(s) encontrado(s):")
                for p in resultados:
                    print(p)
            else:
                print(" Nenhum produto corresponde à busca.")

        elif opcao == 6:
            print("--- REGISTRAR VENDA ---")
            cod = obter_int("Código do produto vendido: ")
            qtd_venda =obter_int("Quantidade vendida: ")
            if gerenciador.registrar_venda(cod, qtd_venda):
                log_operacao(f"Venda de {qtd_venda} unidades do produto {cod}.")

        elif opcao ==7:
            print("--- LISTAGEM DE PRODUTOS (ORDEM CRESCENTE DE CÓDIGO) ---")
            produtos =gerenciador.listar_produtos_ordenados()
            if not produtos:
                print("Estoque vazio.")
            for p in produtos:
                print(p)

        elif opcao == 8:
            print("--- FILTRAR POR CATEGORIA ---")
            cat = obter_string_nao_vazia("Digite a categoria desejada: ")
            resultados= gerenciador.listar_por_categoria(cat)
            if resultados:
                for p in resultados:
                    print(p)
            else:
                print(f"Nenhum produto cadastrado na categoria'{cat}'.")

        elif opcao == 9:
            print(f"--- RELATORIO DE ESTOQUE BAIXO (Limite atual: < {limite_estoque_baixo})--")
            resultados = gerenciador.relatorio_estoque_baixo(limite_estoque_baixo)
            if resultados:
                for p in resultados:
                    print(f"{p.nome} - Restam apenas {p.quantidade} unidades!")
            else:
                print("Tudo sob controle! Nenhum produto abaixo do limite de alerta.")

        elif opcao == 10:
            print("--- CONFIGURAR ALERTA DE ESTOQUE ---")
            limite_estoque_baixo = obter_int(f"Defina o novo limite (Atual: {limite_estoque_baixo}): ")
            print(f" Limite updated para {limite_estoque_baixo} unidades.")

        elif opcao == 11:
            print(" Salvando dados e encerrando o sistema...")
            if arquivos.salvar_dados(ARQUIVO_DADOS, gerenciador.vetor_nao_ordenado):
                print(" Dados salvos com sucesso! Até logo.")
            break
        else:
            print(" Opção invalida! Escolha um numero do menu de 1 a 11.")

if __name__ =="__main_":
    main()