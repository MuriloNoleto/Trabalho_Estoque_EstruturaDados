import json
from produto import Produto

def salvar_dados(caminho_arquivo, vetor_nao_ordenado):
    try:
        dados_dict = [produto.to_dict() for produto in vetor_nao_ordenado]
        with open(caminho_arquivo,'w', encoding='utf-8') as f:
            json.dump(dados_dict, f,indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"Erro ao salvar dados:{e}")
        return False

def carregar_dados(caminho_arquivo):
    vetor_nao_ordenado= []
    vetor_ordenado = []
    
    try:
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            dados_dict =json.load(f)
            
        for dados in dados_dict:
            prod=Produto(
                dados[' codigo '], 
                dados['nome' ], 
                dados['categoria'], 
                dados['preco'], 
                dados['quantidade']
            )
            vetor_nao_ordenado.append(prod)
            _inserir_ordenado_interno(vetor_ordenado, prod)
            
    except FileNotFoundError:
        return [], []
    except Exception as e:
        print(f"Erro ao carregar dados (criando novo banco de dados): {e} ")
        return [],[]
        
    return vetor_nao_ordenado, vetor_ordenado

def _inserir_ordenado_interno(lista, produto):
    i = 0
    while i< len(lista) and lista[i].codigo< produto.codigo:
        i+=1
    lista.insert(i,produto)