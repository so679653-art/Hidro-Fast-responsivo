import sqlite3

from flask import Flask, render_template, request, redirect, session, g
from banco import init_db, seed_db

app = Flask(__name__)
app.secret_key = "sua_chave_secreta_aqui"


def get_db():
    db = getattr(g, "db", None)
    if db is None:
        db = g.db = sqlite3.connect("database.db")
        db.row_factory = sqlite3.Row
    return db


@app.teardown_appcontext
def close_db(exception):
    db = getattr(g, "db", None)
    if db is not None:
        db.close()


init_db()
seed_db()

menus = {
    "Boteco Badalado": [
        {
            "categoria": "Hambúrgueres",
            "itens": [
                {"nome": "X-Burger", "preco": 15.0, "descricao": "Hambúrguer bovino clássico com queijo e alface."},
                {"nome": "X-Bacon", "preco": 18.0, "descricao": "Pão macio, bacon crocante e molho especial."},
                {"nome": "Cheddar Duplo", "preco": 22.0, "descricao": "Dois burgers suculentos com muito cheddar derretido."},
                {"nome": "Chicken Burger", "preco": 17.0, "descricao": "Filé de frango empanado, maionese e alface fresca."},
                {"nome": "Veggie Smash", "preco": 16.5, "descricao": "Hambúrguer vegetariano com molho agridoce."},
                {"nome": "Triplo Burger", "preco": 28.0, "descricao": "Três carnes, queijo, bacon e cebola caramelizada."}
            ]
        },
        {
            "categoria": "Acompanhamentos",
            "itens": [
                {"nome": "Batata Frita", "preco": 10.0, "descricao": "Porção crocante com sal e ervas."},
                {"nome": "Anéis de Cebola", "preco": 12.0, "descricao": "Anéis empanados e dourados."},
                {"nome": "Onion Rings", "preco": 13.0, "descricao": "Cebolas empanadas com toque de páprica."},
                {"nome": "Batata Rústica", "preco": 14.0, "descricao": "Batatas temperadas com alecrim e parmesão."}
            ]
        },
        {
            "categoria": "Bebidas",
            "itens": [
                {"nome": "Refrigerante 350ml", "preco": 6.0, "descricao": "Escolha sua bebida gelada favorita."},
                {"nome": "Suco Natural", "preco": 8.0, "descricao": "Suco fresco preparado na hora."},
                {"nome": "Cerveja Long Neck", "preco": 12.0, "descricao": "Opção gelada para acompanhar seu lanche."},
                {"nome": "Milkshake Ovomaltine", "preco": 16.0, "descricao": "Milkshake cremoso com crocantes de Ovomaltine."}
            ]
        },
        {
            "categoria": "Sobremesas",
            "itens": [
                {"nome": "Brownie", "preco": 12.0, "descricao": "Brownie quente com calda de chocolate."},
                {"nome": "Petit Gateau", "preco": 18.0, "descricao": "Bolo de chocolate com recheio cremoso."}
            ]
        }
    ],
    "Pizzarela": [
        {
            "categoria": "Pizzas",
            "itens": [
                {"nome": "Mussarela", "preco": 28.0, "descricao": "Queijo mussarela, molho de tomate e orégano."},
                {"nome": "Calabresa", "preco": 30.0, "descricao": "Fatias generosas de calabresa e cebola."},
                {"nome": "Portuguesa", "preco": 33.0, "descricao": "Presunto, ovos, cebola, ervilhas e azeitonas."},
                {"nome": "Quatro Queijos", "preco": 35.0, "descricao": "Mussarela, catupiry, provolone e parmesão."},
                {"nome": "Frango com Catupiry", "preco": 36.0, "descricao": "Frango desfiado e catupiry cremoso."},
                {"nome": "Pepperoni", "preco": 34.0, "descricao": "Pepperoni fatiado com muito queijo derretido."}
            ]
        },
        {
            "categoria": "Massas",
            "itens": [
                {"nome": "Lasanha Bolonhesa", "preco": 26.0, "descricao": "Camadas de massa com carne e molho gratinado."},
                {"nome": "Espaguete ao Alho e Óleo", "preco": 22.0, "descricao": "Massa leve com alho, azeite e ervas."},
                {"nome": "Penne Alfredo", "preco": 27.0, "descricao": "Molho cremoso com queijo parmesão."}
            ]
        },
        {
            "categoria": "Entradas",
            "itens": [
                {"nome": "Bruschetta", "preco": 16.0, "descricao": "Pão italiano com tomate, manjericão e azeite."},
                {"nome": "Focaccia", "preco": 12.0, "descricao": "Pão temperado com alecrim e sal grosso."}
            ]
        },
        {
            "categoria": "Bebidas",
            "itens": [
                {"nome": "Refrigerante 350ml", "preco": 6.0, "descricao": "Bebida gelada para acompanhar sua pizza."},
                {"nome": "Água com Gás", "preco": 5.0, "descricao": "Água com gás para combinar com massa."},
                {"nome": "Suco de Laranja", "preco": 9.0, "descricao": "Suco natural refrescante."},
                {"nome": "Vinho Tinto 250ml", "preco": 18.0, "descricao": "Taça de vinho para harmonizar."}
            ]
        }
    ],
    "Japa G": [
        {
            "categoria": "Sushis",
            "itens": [
                {"nome": "Hot Roll", "preco": 28.0, "descricao": "Roll crocante com salmão e cream cheese."},
                {"nome": "California Roll", "preco": 25.0, "descricao": "Roll com kani, pepino e abacate."},
                {"nome": "Salmão Nigiri", "preco": 20.0, "descricao": "Fatias de salmão fresco sobre arroz."},
                {"nome": "Ebi Tempura", "preco": 29.0, "descricao": "Camarões empanados em tempura crocante."},
                {"nome": "Roll de Pepino", "preco": 22.0, "descricao": "Roll leve e refrescante de pepino."}
            ]
        },
        {
            "categoria": "Temakis",
            "itens": [
                {"nome": "Temaki de Salmão", "preco": 18.0, "descricao": "Temaki com salmão fresco e arroz temperado."},
                {"nome": "Temaki de Atum", "preco": 19.0, "descricao": "Temaki com atum e maionese especial."},
                {"nome": "Temaki de Camarão", "preco": 21.0, "descricao": "Temaki com camarão crocante e alface."}
            ]
        },
        {
            "categoria": "Pratos Quentes",
            "itens": [
                {"nome": "Yakissoba", "preco": 27.0, "descricao": "Macarrão com legumes e molho oriental."},
                {"nome": "Harumaki", "preco": 12.0, "descricao": "Rolinho primavera crocante."},
                {"nome": "Curry Japonês", "preco": 30.0, "descricao": "Arroz com curry suave e vegetais."},
                {"nome": "Gyoza", "preco": 18.0, "descricao": "Pasteizinhos japoneses recheados."}
            ]
        },
        {
            "categoria": "Bebidas",
            "itens": [
                {"nome": "Chá Verde", "preco": 6.0, "descricao": "Chá quente tradicional."},
                {"nome": "Água de Coco", "preco": 8.0, "descricao": "Refrescante e natural."}
            ]
        }
    ],
    "Ponto do Baião": [
        {
            "categoria": "Lanches",
            "itens": [
                {"nome": "X-Tudo", "preco": 20.0, "descricao": "Hambúrguer completo com tudo que tem direito."},
                {"nome": "Mini Cuscuz", "preco": 14.0, "descricao": "Cuscuz macio com manteiga."},
                {"nome": "Acarajé", "preco": 19.0, "descricao": "Bolinho de feijão com vatapá e camarão."}
            ]
        },
        {
            "categoria": "Pratos Regionais",
            "itens": [
                {"nome": "Escondidinho", "preco": 26.0, "descricao": "Purê de mandioca com carne seca."},
                {"nome": "Feijão Tropeiro", "preco": 24.0, "descricao": "Feijão temperado com bacon e couve."}
            ]
        },
        {
            "categoria": "Bebidas",
            "itens": [
                {"nome": "Suco de Caju", "preco": 8.0, "descricao": "Suco natural de caju com gelo."},
                {"nome": "Refrigerante 350ml", "preco": 6.0, "descricao": "Refrigerante gelado para acompanhar."}
            ]
        },
        {
            "categoria": "Sobremesas",
            "itens": [
                {"nome": "Pudim", "preco": 10.0, "descricao": "Pudim cremoso com calda caramelizada."},
                {"nome": "Cocada", "preco": 9.0, "descricao": "Cocada tradicional de forno."}
            ]
        }
    ]
}

combos_by_restaurante = {
    "Boteco Badalado": [
        {"nome": "Combo Burger Mania", "descricao": "Dois burgers, batata rústica e refrigerante.", "preco": 55.0},
        {"nome": "Combo Família", "descricao": "X-Burger, X-Bacon, batata e 2 bebidas.", "preco": 72.0}
    ],
    "Pizzarela": [
        {"nome": "Combo Pizza Festa", "descricao": "Pizza grande, bruschetta e refrigerante.", "preco": 68.0},
        {"nome": "Combo Massa Completa", "descricao": "Lasanha, penne Alfredo e água com gás.", "preco": 64.0}
    ],
    "Japa G": [
        {"nome": "Combo Sushi Seleção", "descricao": "Hot roll, California roll e chá verde.", "preco": 62.0},
        {"nome": "Combo Temaki Mix", "descricao": "Temaki de salmão, temaki de atum e guioza.", "preco": 58.0}
    ],
    "Ponto do Baião": [
        {"nome": "Combo Nordestino", "descricao": "X-Tudo, cuscuz e suco de caju.", "preco": 42.0},
        {"nome": "Combo Regional", "descricao": "Escondidinho, feijão tropeiro e água.", "preco": 50.0}
    ],
    "Cardápio": [
        {"nome": "Combo Popular", "descricao": "Seleção de itens favoritos de todos os restaurantes.", "preco": 56.0},
        {"nome": "Combo Rápido", "descricao": "Prato rápido com bebida gelada.", "preco": 42.0}
    ]
}

restaurantes_info = {
    "Boteco Badalado": {
        "descricao": "Hambúrgueres artesanais, acompanhamentos crocantes e bebidas geladas para a galera.",
        "imagem": "Boteco Badalado.png"
    },
    "Pizzarela": {
        "descricao": "Pizzas clássicas e especiais feitas na hora, com massa fina e recheios generosos.",
        "imagem": "Pizzarela.png"
    },
    "Japa G": {
        "descricao": "Comida japonesa pronta para entrega: sushis, temakis e combos fresquinhos.",
        "imagem": "Japa G.png"
    },
    "Ponto do Baião": {
        "descricao": "Lanches regionais, bebidas geladas e sobremesas caseiras para matar a fome rápida.",
        "imagem": "Ponto do Baião.png"
    }
}

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")

        if email and senha:
            conn = get_db()
            usuario = conn.execute(
                "SELECT nome, senha FROM usuarios WHERE email = ?",
                (email,)
            ).fetchone()

            if usuario and usuario["senha"] == senha:
                session["usuario"] = usuario["nome"]
                session["email"] = email
                return redirect("/")

    return render_template("login.html")


@app.route("/cadastro")
def cadastro():
    return render_template("cadastro.html")


@app.route("/cadastro02")
def cadastro02():
    return render_template("cadastro02.html")


@app.route("/cadastro_entregador")
def cadastro_entregador():
    return render_template("cadastro_entregador.html")


@app.route("/cadastrar_entregador", methods=["POST"])
def cadastrar_entregador():
    nome = request.form.get("nome")
    email = request.form.get("email")
    telefone = request.form.get("telefone")
    veiculo = request.form.get("veiculo")
    placa = request.form.get("placa")
    senha = request.form.get("senha")
    confirmacao = request.form.get("confirmacao")

    if not nome or not email or not telefone or not veiculo or not placa or not senha or senha != confirmacao:
        return redirect("/cadastro_entregador")

    conn = get_db()
    conn.execute(
        "INSERT INTO entregadores (nome, email, telefone, veiculo, placa) VALUES (?, ?, ?, ?, ?)",
        (nome, email, telefone, veiculo, placa)
    )
    conn.commit()

    session["usuario"] = nome
    session["email"] = email
    return redirect("/")


@app.route("/cadastro_restaurante")
def cadastro_restaurante():
    return render_template("cadastro_restaurante.html")


@app.route("/cadastrar_restaurante", methods=["POST"])
def cadastrar_restaurante():
    restaurante = request.form.get("restaurante")
    proprietario = request.form.get("proprietario")
    culinaria = request.form.get("culinaria")
    telefone = request.form.get("telefone")
    email = request.form.get("email")
    senha = request.form.get("senha")
    confirmacao = request.form.get("confirmacao")

    if not restaurante or not proprietario or not culinaria or not telefone or not email or not senha or senha != confirmacao:
        return redirect("/cadastro_restaurante")

    conn = get_db()
    conn.execute(
        "INSERT INTO restaurantes_cadastrados (restaurante, proprietario, culinaria, telefone, email) VALUES (?, ?, ?, ?, ?)",
        (restaurante, proprietario, culinaria, telefone, email)
    )
    conn.commit()

    session["usuario"] = proprietario
    session["email"] = email
    return redirect("/")


@app.route("/cadastrar", methods=["POST"])
def cadastrar():
    nome = request.form.get("nome")
    email = request.form.get("email")
    senha = request.form.get("senha")
    confirmacao = request.form.get("confirmacao")

    if not nome or not email or not senha or senha != confirmacao:
        return redirect("/cadastro")

    conn = get_db()
    existing = conn.execute(
        "SELECT 1 FROM usuarios WHERE email = ?",
        (email,)
    ).fetchone()

    if existing:
        return redirect("/cadastro")

    conn.execute(
        "INSERT INTO usuarios (nome, email, senha) VALUES (?, ?, ?)",
        (nome, email, senha)
    )
    conn.commit()

    session["usuario"] = nome
    session["email"] = email
    return redirect("/")


@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect("/")


@app.route("/restaurantes")
def restaurantes():
    conn = get_db()
    cadastros = conn.execute(
        "SELECT restaurante, proprietario, culinaria FROM restaurantes_cadastrados"
    ).fetchall()
    return render_template("restaurantes.html", restaurantes_cadastrados=cadastros)


@app.route("/cardapio")
def cardapio():
    restaurante = request.args.get("restaurante", "Cardápio")
    conn = get_db()

    if restaurante == "Cardápio":
        itens = conn.execute(
            "SELECT p.nome, p.preco, p.descricao, p.categoria, r.nome AS restaurante "
            "FROM produtos p "
            "LEFT JOIN restaurantes r ON p.restaurante_id = r.id "
            "ORDER BY p.categoria, r.nome, p.nome"
        ).fetchall()

        grupos = {}
        for item in itens:
            categoria = item["categoria"] or "Destaques"
            grupos.setdefault(categoria, []).append({
                "nome": item["nome"],
                "preco": item["preco"],
                "descricao": item["descricao"],
                "origem": item["restaurante"]
            })

        menu = [{"categoria": categoria, "itens": itens} for categoria, itens in grupos.items()]
        info = {
            "descricao": "Seleção de pratos populares e suas origens nos nossos restaurantes parceiros.",
            "imagem": None
        }
        restaurantes_disponiveis = [
            row["nome"] for row in conn.execute(
                "SELECT nome FROM restaurantes ORDER BY nome"
            ).fetchall()
        ]
    else:
        restaurante_row = conn.execute(
            "SELECT nome, descricao, imagem FROM restaurantes WHERE nome = ?",
            (restaurante,)
        ).fetchone()

        if restaurante_row:
            info = {
                "descricao": restaurante_row["descricao"],
                "imagem": restaurante_row["imagem"]
            }
        else:
            info = {
                "descricao": "Escolha um restaurante e confira o cardápio completo.",
                "imagem": None
            }

        itens = conn.execute(
            "SELECT p.nome, p.preco, p.descricao, p.categoria "
            "FROM produtos p "
            "JOIN restaurantes r ON p.restaurante_id = r.id "
            "WHERE r.nome = ? "
            "ORDER BY p.categoria, p.nome",
            (restaurante,)
        ).fetchall()

        grupos = {}
        for item in itens:
            categoria = item["categoria"] or "Principal"
            grupos.setdefault(categoria, []).append({
                "nome": item["nome"],
                "preco": item["preco"],
                "descricao": item["descricao"],
                "origem": None
            })

        menu = [{"categoria": categoria, "itens": itens} for categoria, itens in grupos.items()]
        restaurantes_disponiveis = [
            row["nome"] for row in conn.execute(
                "SELECT nome FROM restaurantes WHERE nome != ? ORDER BY nome",
                (restaurante,)
            ).fetchall()
        ]

    combos = combos_by_restaurante.get(restaurante, combos_by_restaurante["Cardápio"])
    return render_template(
        "cardapio.html",
        restaurante=restaurante,
        menu=menu,
        restaurante_descricao=info["descricao"],
        restaurante_imagem=info["imagem"],
        outros_restaurantes=restaurantes_disponiveis,
        combos=combos
    )


@app.route("/carrinho")
def carrinho():
    return render_template("carrinho.html")


@app.route("/parceiros")
def parceiros():
    return render_template("parceiros.html")


if __name__ == "__main__":
    app.run(debug=True)