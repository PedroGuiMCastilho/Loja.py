from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "segredo"

# Lista de produtos
produtos = [
    {"id": 1, "nome": "Rodas Aro 17 Works TE37", "preco": 5000, "imagem": "produtos/filtro.png"},
    {"id": 2, "nome": "Turbo Compressor", "preco": 17000, "imagem": "produtos/turbo.png"},
    {"id": 3, "nome": "Aerofólio pequeno", "preco": 1000, "imagem": "produtos/aerofolio.png"},
    {"id": 4, "nome": "Bodykit LBWK", "preco": 40000, "imagem": "produtos/bodykit.png"},
    {"id": 5, "nome": "Bodykit Rocket Bunny Pandem", "preco": 30000, "imagem": "produtos/bodykit2.png"},
    {"id": 6, "nome": "Ponteira de escapamento de titânio", "preco": 100000, "imagem": "produtos/ponteira.png"},
    {"id": 7, "nome": "Kit turbo", "preco": 10000, "imagem": "produtos/kit.png"},
    {"id": 8, "nome": "Rollcage", "preco": 5000, "imagem": "produtos/rollcage.png"},
    {"id": 9, "nome": "Volante esportivo", "preco": 500, "imagem": "produtos/volante.png"},
    {"id": 10, "nome": "Freio de mão hidráulico", "preco": 800, "imagem": "produtos/freio.png"},
    {"id": 11, "nome": "Pinça de freio Brembo", "preco": 400, "imagem": "produtos/pinca.png"},
    {"id": 12, "nome": "Disco de freio ventilado", "preco": 600, "imagem": "produtos/disco.png"},
    {"id": 13, "nome": "Pneus ToyoTires", "preco": 450, "imagem": "produtos/pneus.png"},
    {"id": 14, "nome": "Manômetro", "preco": 300, "imagem": "produtos/manometro.png"},
    {"id": 15, "nome": "Racebox", "preco": 5000, "imagem": "produtos/racebox.png"},
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/produtos")
def lista_produtos():
    busca = request.args.get("busca")
    if busca:
        resultados = [p for p in produtos if busca.lower() in p["nome"].lower()]
    else:
        resultados = produtos
    return render_template("produtos.html", produtos=resultados)

@app.route("/sobre")
def sobre():
    return render_template("sobre.html")

@app.route("/contato")
def contato():
    return render_template("contato.html")

@app.route("/carrinho")
def carrinho():
    carrinho = session.get("carrinho", [])
    return render_template("carrinho.html", carrinho=carrinho)

@app.route("/add_carrinho/<int:id>")
def add_carrinho(id):
    produto = next((p for p in produtos if p["id"] == id), None)
    if produto:
        carrinho = session.get("carrinho", [])
        carrinho.append(produto)
        session["carrinho"] = carrinho
    return redirect(url_for("carrinho"))

@app.route("/remover_carrinho/<int:id>")
def remover_carrinho(id):
    carrinho = session.get("carrinho", [])
    carrinho = [p for p in carrinho if p["id"] != id]
    session["carrinho"] = carrinho
    return redirect(url_for("carrinho"))

if __name__ == "__main__":
    app.run(debug=True)
