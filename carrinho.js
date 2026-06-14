function carregarCarrinho() {
    const lista = document.getElementById("lista");
    const totalDiv = document.getElementById("total");
    const checkoutButton = document.getElementById("checkoutButton");
    const paymentMethod = document.getElementById("paymentMethod");
    const message = document.getElementById("message");
    const summary = document.querySelector(".summary");

    let carrinho = JSON.parse(localStorage.getItem("carrinho")) || [];

    lista.innerHTML = "";
    if (message) {
        message.classList.remove("active");
    }

    if (carrinho.length === 0) {
        lista.innerHTML = "<p>Seu carrinho está vazio.</p>";
        totalDiv.innerHTML = "";
        if (checkoutButton) {
            checkoutButton.disabled = true;
        }
        if (summary) {
            summary.style.display = "none";
        }
        return;
    }

    if (summary) {
        summary.style.display = "flex";
    }

    let total = 0;

    carrinho.forEach((produto, index) => {
        total += produto.preco;

        lista.innerHTML += `
            <div class="item">
                <div>
                    <h3>${produto.nome}</h3>
                    <p>R$ ${produto.preco.toFixed(2)}</p>
                </div>

                <button onclick="removerItem(${index})">
                    Remover
                </button>
            </div>
        `;
    });

    totalDiv.innerHTML = `Total: R$ ${total.toFixed(2)}`;
    atualizarPagamento();
    if (checkoutButton) {
        checkoutButton.disabled = carrinho.length === 0 || !paymentMethod || paymentMethod.value === "";
    }
}

function atualizarPagamento() {
    const paymentMethod = document.getElementById("paymentMethod");
    const cardSection = document.getElementById("cardSection");
    const pixSection = document.getElementById("pixSection");
    const boletoSection = document.getElementById("boletoSection");
    const dinheiroSection = document.getElementById("dinheiroSection");
    const paymentInfo = document.getElementById("paymentInfo");
    const checkoutButton = document.getElementById("checkoutButton");

    if (!paymentMethod) {
        return;
    }

    const method = paymentMethod.value;
    const paymentVisible = method !== "";

    cardSection.classList.toggle("active", method === "Cartão de crédito");
    pixSection.classList.toggle("active", method === "PIX");
    boletoSection.classList.toggle("active", method === "Boleto");
    dinheiroSection.classList.toggle("active", method === "Dinheiro");

    if (paymentInfo) {
        paymentInfo.classList.toggle("active", paymentVisible);
    }

    if (checkoutButton) {
        const carrinho = JSON.parse(localStorage.getItem("carrinho")) || [];
        checkoutButton.disabled = carrinho.length === 0 || method === "";
    }
}

function removerItem(index) {
    let carrinho = JSON.parse(localStorage.getItem("carrinho")) || [];

    carrinho.splice(index, 1);

    localStorage.setItem("carrinho", JSON.stringify(carrinho));

    carregarCarrinho();
}

function limparCarrinho() {
    localStorage.removeItem("carrinho");
    carregarCarrinho();
    mostrarMensagem("Carrinho limpo com sucesso.");
}

function finalizarCompra() {
    let carrinho = JSON.parse(localStorage.getItem("carrinho")) || [];
    const paymentMethod = document.getElementById("paymentMethod");
    const methodName = paymentMethod ? paymentMethod.value : "";

    if (carrinho.length === 0) {
        mostrarMensagem("Seu carrinho está vazio. Adicione um item para finalizar a compra.");
        return;
    }

    if (!methodName || methodName === "") {
        mostrarMensagem("Por favor selecione uma forma de pagamento antes de finalizar a compra.");
        return;
    }

    if (methodName === "Cartão de crédito") {
        const cardName = document.getElementById("cardName").value.trim();
        const cardNumber = document.getElementById("cardNumber").value.trim();
        const cardExpiry = document.getElementById("cardExpiry").value.trim();
        const cardCvv = document.getElementById("cardCvv").value.trim();

        if (!cardName || !cardNumber || !cardExpiry || !cardCvv) {
            mostrarMensagem("Preencha todos os dados do cartão para finalizar a compra.");
            return;
        }
    }

    if (methodName === "PIX") {
        const pixKey = document.getElementById("pixKey").value.trim();
        const pixName = document.getElementById("pixName").value.trim();

        if (!pixKey || !pixName) {
            mostrarMensagem("Preencha a chave PIX e o nome do titular para finalizar a compra.");
            return;
        }
    }

    localStorage.removeItem("carrinho");
    carregarCarrinho();
    mostrarMensagem(`Compra finalizada com sucesso! Pagamento via ${methodName}. Obrigado por comprar conosco.`);
}

function mostrarMensagem(texto) {
    const message = document.getElementById("message");

    message.innerText = texto;
    message.classList.add("active");

    setTimeout(() => {
        message.classList.remove("active");
    }, 4500);
}

window.onload = function () {
    carregarCarrinho();

    const paymentMethod = document.getElementById("paymentMethod");
    if (paymentMethod) {
        paymentMethod.addEventListener("change", atualizarPagamento);
    }
};
