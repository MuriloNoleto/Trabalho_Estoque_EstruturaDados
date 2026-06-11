from produto import Produto

class GerenciadorEstoque:
    def __init__(self):
        self.vetor_nao_ordenado = []
        self.vetor_ordenado = []

    def busca_binaria(self, codigo):
        inicio = 0
        fim = len(self.vetor_ordenado) - 1
        
        while inicio <= fim:
            meio =(inicio + fim) //2
            if self.vetor_ordenado[meio].codigo == codigo:
                return meio
            elif self.vetor_ordenado[meio].codigo < codigo:
                inicio =meio + 1
            else:
                fim=meio-1
        return -1

    def busca_linear_por_nome(self, nome):
        resultados = []
        nome_busca =nome.lower().strip()
        for produto in self.vetor_nao_ordenado:
            if nome_busca in produto.nome.lower():
                resultados.append(produto)
        return resultados

    def _inserir_ordenado(self, produto):
        i=0
        while i < len(self.vetor_ordenado) and self.vetor_ordenado[i].codigo < produto.codigo:
            i+= 1
        self.vetor_ordenado.insert(i, produto)

    def cadastrar_produto(self, codigo, nome, categoria, preco, quantidade):
        if self.busca_binaria(codigo) != -1:
            print("Erro: Já existe um produto cadastrado com este codigo")
            return False
        
        novo_produto = Produto(codigo, nome, categoria, preco, quantidade)
        
        self.vetor_nao_ordenado.append(novo_produto)
        self._inserir_ordenado(novo_produto)
        print("Produto cadastrado com sucesso")
        return True

    def editar_produto(self, codigo, nome, preco, quantidade, categoria):
        idx_ordenado = self.busca_binaria(codigo)
        if idx_ordenado ==-1:
            print("Produto não encontrado.")
            return False
            
        produto_ord = self.vetor_ordenado[idx_ordenado]
        
        produto_ord.nome = nome.strip()
        produto_ord.categoria = categoria.strip()
        produto_ord.set_preco(preco)
        produto_ord.set_quantidade(quantidade)
        
        for produto_nao_ord in self.vetor_nao_ordenado:
            if produto_nao_ord.codigo == codigo:
                produto_nao_ord.nome = nome.strip()
                produto_nao_ord.categoria = categoria.strip()
                produto_nao_ord.set_preco(preco)
                produto_nao_ord.set_quantidade(quantidade)
                break
                
        print(" Produto editado com sucesso!")
        return True

    def remover_produto(self, codigo):
        idx_ordenado = self.busca_binaria(codigo)
        if idx_ordenado == -1:
            print("Produto não encontrado para remoção")
            return False
            
        self.vetor_ordenado.pop(idx_ordenado)
        
        for i, prod in enumerate(self.vetor_nao_ordenado):
            if prod.codigo == codigo:
                self.vetor_nao_ordenado.pop(i)
                break
                
        print("Produto removido com sucesso!")
        return True

    def registrar_venda(self, codigo, quantidade_venda):
        if quantidade_venda <= 0:
            print("Quantidade de venda precisa ser maior que zero.")
            return False
            
        idx_ordenado = self.busca_binaria(codigo)
        if idx_ordenado == -1:
            print(" Produto não encontrado para venda.")
            return False
            
        produto = self.vetor_ordenado[idx_ordenado]
        
        if produto.quantidade < quantidade_venda:
            print(f" Venda recusada: Estoque insuficiente.Estoque atual: {produto.quantidade}")
            return False
            
        produto.set_quantidade(produto.quantidade - quantidade_venda)
        print(f"Venda registrada! {quantidade_venda}x '{produto.nome}' vendidos.")
        return True

    def listar_produtos_ordenados(self):
        return self.vetor_ordenado

    def listar_por_categoria(self,categoria):
        categoria_busca = categoria.lower().strip()
        return [p for p in self.vetor_nao_ordenado if p.categoria.lower()==categoria_busca]

    def relatorio_estoque_baixo(self, limite_configuravel):
        return [p for p in self.vetor_nao_ordenado if p.quantidade <limite_configuravel]