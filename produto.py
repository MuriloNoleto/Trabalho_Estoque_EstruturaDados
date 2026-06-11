class Produto:
    def __init__(self, codigo, nome, categoria, preco, quantidade):
        self.codigo=int(codigo)
        self.nome=str(nome).strip()
        self.categoria =str(categoria).strip()
        self.set_preco(preco)
        self.set_quantidade(quantidade)

    def set_preco(self, preco):
        if preco <= 0:
            raise ValueError("O preço deve ser estritamente positivo (maior que zero).")
        self.preco=float(preco)

    def set_quantidade(self, quantidade):
        if quantidade < 0:
            raise ValueError("A quantidade não pode ser negativa.")
        self.quantidade= int(quantidade)

    def to_dict(self):
        return {
            "codigo":self.codigo,
            "nome":self.nome,
            "categoria": self.categoria,
            "preco": self.preco,
            "quantidade" :self.quantidade
        }

    def __str__(self):
        return f"Cód: {self.codigo} | Nome:{self.nome}| Cat:{self.categoria} | Preço:R${self.preco:.2f}|Qtd:{self.quantidade}"