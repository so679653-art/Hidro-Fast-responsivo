function adicionarCarrinho(botao) {
    let carrinho = JSON.parse(localStorage.getItem("carrinho")) || [];

    const produto = {
        nome: botao.dataset.nome,
        preco: parseFloat(botao.dataset.preco)
    };

    carrinho.push(produto);

    localStorage.setItem("carrinho", JSON.stringify(carrinho));

    alert(`${produto.nome} foi adicionado ao carrinho!`);
}