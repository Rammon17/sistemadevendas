#Padrão Comportamental: State

class Estado:
    def proximo(self, pedido): pass

class Aberto(Estado):
    def __str__(self): return "Aberto"
    def proximo(self, pedido):
        if not pedido.itens:
            print("\n[ERRO] O pedido está vazio!")
        else:
            print("\n-> Pedido enviado para cozinha (Preparando)...")
            pedido.estado = Preparando()

class Preparando(Estado):
    def __str__(self): return "Preparando"
    def proximo(self, pedido):
        print("\n-> Pedido finalizado e entregue!")
        pedido.estado = Finalizado()

class Finalizado(Estado):
    def __str__(self): return "Finalizado"
    def proximo(self, pedido): print("\n[AVISO] Este pedido já foi encerrado.")

#Padrão Estrutural Decorator 

class Item:
    def get_nome(self): pass
    def get_preco(self): pass

class Hambúrguer(Item):
    def get_nome(self): return "Hambúrguer"
    def get_preco(self): return 15.0

class Decorador(Item):
    def __init__(self, item): self.item = item
    def get_nome(self): return self.item.get_nome()
    def get_preco(self): return self.item.get_preco()

class Queijo(Decorador):
    def get_nome(self): return self.item.get_nome() + " + Queijo"
    def get_preco(self): return self.item.get_preco() + 3.0

class Bacon(Decorador):
    def get_nome(self): return self.item.get_nome() + " + Bacon"
    def get_preco(self): return self.item.get_preco() + 5.0

class Ovo(Decorador):
    def get_nome(self): return self.item.get_nome() + " + Ovo"
    def get_preco(self): return self.item.get_preco() + 2.0



# Classe Principal 
class Pedido:
    def __init__(self):
        self.estado = Aberto()
        self.itens = []
    
    def adicionar(self, item): self.itens.append(item)
    def avancar(self): self.estado.proximo(self)
    def total(self): return sum(i.get_preco() for i in self.itens)


def main():
    pedido = Pedido()
    print("=== BEM-VINDO À LANCHONETE POO ===")
    
    while True:
        print(f"\n--- Status: {pedido.estado} | Total: R${pedido.total():.2f} ---")
        print("1. Adicionar Hambúrguer (R$15)")
        print("2. Adicionar Queijo no último item (+R$3)")
        print("3. Adicionar Bacon no último item (+R$5)")
        print("5. Adicionar Ovo no último item (+R$2)")
        print("4. Avançar status do pedido")
        print("0. Sair")
        
        op = input("Escolha uma opção: ")
        
        if op == "1": 
            pedido.adicionar(Hambúrguer())
            print("Hambúrguer adicionado!")
        elif op == "2" and pedido.itens: 
            pedido.itens[-1] = Queijo(pedido.itens[-1])
            print("Queijo adicionado!")
        elif op == "3" and pedido.itens: 
            pedido.itens[-1] = Bacon(pedido.itens[-1])
            print("Bacon adicionado!")
        elif op == "5" and pedido.itens: 
            pedido.itens[-1] = Ovo(pedido.itens[-1])
            print("Ovo adicionado!")
        elif op == "4": 
            pedido.avancar()
        elif op == "0": 
            print("Saindo...")
            break
        else: 
            print("Opção inválida ou pedido vazio!")

if __name__ == "__main__":
    main()