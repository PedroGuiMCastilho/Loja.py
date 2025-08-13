produtos = [
    {"id": 1, "nome": "Rodas Aro 17 Works TE37", "preco": 5000.00, "imagem": "rodas.jpg"},
    {"id": 2, "nome": "Turbo Compressor", "preco": 17000.00, "imagem": "turbo.jpg"},
    {"id": 3, "nome": "Aerofólio pequeno", "preco": 1000.00, "imagem": "aerofolio.jpg"},
    {"id": 4, "nome": "Bodykit LBWK", "preco": 40000.00, "imagem": "bodykit.jpg"},
    {"id": 5, "nome": "Bodykit Rocket Bunny Pandem", "preco": 30000.00, "imagem": "bodykit2.jpg"},
    {"id": 6, "nome": "Ponteira de escapamento de titânio", "preco": 100000.00, "imagem": "ponteira.jpg"},
    {"id": 7, "nome": "Kit turbo", "preco": 10000.00, "imagem": "kit.jpg"},
    {"id": 8, "nome": "Rollcage", "preco": 5000.00, "imagem": "rollcage.jpg"},
    {"id": 9, "nome": "Volante esportivo", "preco": 500.00, "imagem": "volante.jpg"},
    {"id": 10, "nome": "Freio de mão hidráulico", "preco": 800.00, "imagem": "freio.jpg"},
    {"id": 11, "nome": "Pinça de freio brembo", "preco": 400.00, "imagem": "pinca.jpg"},
    {"id": 12, "nome": "Disco de freio ventilado", "preco": 600.00, "imagem": "disco.jpg"},
    {"id": 13, "nome": "Pneus ToyoTires", "preco": 450.00, "imagem": "pneus.jpg"},
    {"id": 14, "nome": "Mânometro", "preco": 300.00, "imagem": "manometro.jpg"},
    {"id": 15, "nome": "Racebox", "preco": 5000.00, "imagem": "racebox.jpg"},
]

carrinho = []

def buscar_produto(nome_busca):
    return [
        produto for produto in produtos
        if nome_busca.lower() in produto["nome"].lower()
    ]

def adicionar_ao_carrinho(id_produto, quantidade=1):
    for produto in produtos:
        if produto["id"] == id_produto:
            item = produto.copy()
            item["quantidade"] = quantidade
            carrinho.append(item)
            return True
    return False

def remover_do_carrinho(id_produto):
    for item in carrinho:
        if item["id"] == id_produto:
            carrinho.remove(item)
            return True
    return False

def calcular_total():
    return sum(item["preco"] * item["quantidade"] for item in carrinho)

def listar_carrinho():
    return carrinho