import sqlite3

DATABASE = "database.db"


def init_db():
    conexao = sqlite3.connect(DATABASE)
    conexao.execute("PRAGMA foreign_keys = ON")
    cursor = conexao.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        senha TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS entregadores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL,
        telefone TEXT NOT NULL,
        veiculo TEXT NOT NULL,
        placa TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restaurantes_cadastrados (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurante TEXT NOT NULL,
        proprietario TEXT NOT NULL,
        culinaria TEXT NOT NULL,
        telefone TEXT NOT NULL,
        email TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS restaurantes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL UNIQUE,
        categoria TEXT NOT NULL,
        descricao TEXT,
        imagem TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        restaurante_id INTEGER,
        nome TEXT NOT NULL,
        preco REAL NOT NULL,
        categoria TEXT,
        descricao TEXT,
        FOREIGN KEY (restaurante_id)
            REFERENCES restaurantes(id)
    )
    """)

    restaurante_info = [row[1] for row in cursor.execute("PRAGMA table_info(restaurantes)").fetchall()]
    if "descricao" not in restaurante_info:
        cursor.execute("ALTER TABLE restaurantes ADD COLUMN descricao TEXT")
    if "imagem" not in restaurante_info:
        cursor.execute("ALTER TABLE restaurantes ADD COLUMN imagem TEXT")

    produto_info = [row[1] for row in cursor.execute("PRAGMA table_info(produtos)").fetchall()]
    if "categoria" not in produto_info:
        cursor.execute("ALTER TABLE produtos ADD COLUMN categoria TEXT")
    if "descricao" not in produto_info:
        cursor.execute("ALTER TABLE produtos ADD COLUMN descricao TEXT")

    conexao.commit()
    conexao.close()


def seed_db():
    conexao = sqlite3.connect(DATABASE)
    conexao.execute("PRAGMA foreign_keys = ON")
    cursor = conexao.cursor()

    existente = cursor.execute("SELECT COUNT(*) FROM restaurantes").fetchone()[0]
    if existente > 0:
        conexao.close()
        return

    restaurantes = [
        ("Boteco Badalado", "Hambúrgueres", "Hambúrgueres artesanais, acompanhamentos crocantes e bebidas geladas.", "Boteco Badalado.png"),
        ("Pizzarela", "Pizzas", "Pizzas clássicas e especiais feitas na hora, com massa fina e recheios generosos.", "Pizzarela.png"),
        ("Japa G", "Comida japonesa", "Comida japonesa pronta para entrega: sushis, temakis e combos fresquinhos.", "Japa G.png"),
        ("Ponto do Baião", "Lanches", "Lanches regionais, bebidas geladas e sobremesas caseiras para matar a fome rápida.", "Ponto do Baião.png")
    ]

    produtos = {
        "Boteco Badalado": [
            ("X-Burger", 15.0, "Hambúrguer bovino clássico com queijo e alface.", "Hambúrgueres"),
            ("X-Bacon", 18.0, "Pão macio, bacon crocante e molho especial.", "Hambúrgueres"),
            ("Cheddar Duplo", 22.0, "Dois burgers suculentos com muito cheddar derretido.", "Hambúrgueres"),
            ("Chicken Burger", 17.0, "Filé de frango empanado, maionese e alface fresca.", "Hambúrgueres"),
            ("Veggie Smash", 16.5, "Hambúrguer vegetariano com molho agridoce.", "Hambúrgueres"),
            ("Triplo Burger", 28.0, "Três carnes, queijo, bacon e cebola caramelizada.", "Hambúrgueres"),
            ("Batata Frita", 10.0, "Porção crocante com sal e ervas.", "Acompanhamentos"),
            ("Anéis de Cebola", 12.0, "Anéis empanados e dourados.", "Acompanhamentos"),
            ("Batata Rústica", 14.0, "Batatas temperadas com alecrim e parmesão.", "Acompanhamentos"),
            ("Refrigerante 350ml", 6.0, "Escolha sua bebida gelada favorita.", "Bebidas"),
            ("Suco Natural", 8.0, "Suco fresco preparado na hora.", "Bebidas")
        ],
        "Pizzarela": [
            ("Mussarela", 28.0, "Queijo mussarela, molho de tomate e orégano.", "Pizzas"),
            ("Calabresa", 30.0, "Fatias generosas de calabresa e cebola.", "Pizzas"),
            ("Portuguesa", 33.0, "Presunto, ovos, cebola, ervilhas e azeitonas.", "Pizzas"),
            ("Quatro Queijos", 35.0, "Mussarela, catupiry, provolone e parmesão.", "Pizzas"),
            ("Frango com Catupiry", 36.0, "Frango desfiado e catupiry cremoso.", "Pizzas"),
            ("Pepperoni", 34.0, "Pepperoni fatiado com muito queijo derretido.", "Pizzas"),
            ("Lasanha Bolonhesa", 26.0, "Camadas de massa com carne e molho gratinado.", "Massas"),
            ("Espaguete ao Alho e Óleo", 22.0, "Massa leve com alho, azeite e ervas.", "Massas"),
            ("Penne Alfredo", 27.0, "Molho cremoso com queijo parmesão.", "Massas"),
            ("Bruschetta", 16.0, "Pão italiano com tomate, manjericão e azeite.", "Entradas"),
            ("Focaccia", 12.0, "Pão temperado com alecrim e sal grosso.", "Entradas")
        ],
        "Japa G": [
            ("Hot Roll", 28.0, "Roll crocante com salmão e cream cheese.", "Sushis"),
            ("California Roll", 25.0, "Roll com kani, pepino e abacate.", "Sushis"),
            ("Salmão Nigiri", 20.0, "Fatias de salmão fresco sobre arroz.", "Sushis"),
            ("Ebi Tempura", 29.0, "Camarões empanados em tempura crocante.", "Sushis"),
            ("Roll de Pepino", 22.0, "Roll leve e refrescante de pepino.", "Sushis"),
            ("Temaki de Salmão", 18.0, "Temaki com salmão fresco e arroz temperado.", "Temakis"),
            ("Temaki de Atum", 19.0, "Temaki com atum e maionese especial.", "Temakis"),
            ("Temaki de Camarão", 21.0, "Temaki com camarão crocante e alface.", "Temakis"),
            ("Yakissoba", 27.0, "Macarrão com legumes e molho oriental.", "Pratos Quentes"),
            ("Harumaki", 12.0, "Rolinho primavera crocante.", "Pratos Quentes")
        ],
        "Ponto do Baião": [
            ("X-Tudo", 20.0, "Hambúrguer completo com tudo que tem direito.", "Lanches"),
            ("Mini Cuscuz", 14.0, "Cuscuz macio com manteiga.", "Lanches"),
            ("Acarajé", 19.0, "Bolinho de feijão com vatapá e camarão.", "Lanches"),
            ("Escondidinho", 26.0, "Purê de mandioca com carne seca.", "Pratos Regionais"),
            ("Feijão Tropeiro", 24.0, "Feijão temperado com bacon e couve.", "Pratos Regionais"),
            ("Pudim", 10.0, "Pudim cremoso com calda caramelizada.", "Sobremesas"),
            ("Cocada", 9.0, "Cocada tradicional de forno.", "Sobremesas")
        ]
    }

    for restaurante in restaurantes:
        cursor.execute(
            "INSERT OR IGNORE INTO restaurantes (nome, categoria, descricao, imagem) VALUES (?, ?, ?, ?)",
            restaurante
        )

    conexao.commit()

    for nome, itens in produtos.items():
        restaurante_id = cursor.execute(
            "SELECT id FROM restaurantes WHERE nome = ?",
            (nome,)
        ).fetchone()[0]

        for produto in itens:
            cursor.execute(
                "INSERT INTO produtos (restaurante_id, nome, preco, descricao, categoria) VALUES (?, ?, ?, ?, ?)",
                (restaurante_id, produto[0], produto[1], produto[2], produto[3])
            )

    conexao.commit()
    conexao.close()


if __name__ == "__main__":
    init_db()
    seed_db()
    print("Banco criado e populado!")