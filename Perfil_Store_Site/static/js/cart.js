/* =========================================
   PERFIL STORE - SISTEMA DE CARRINHO
========================================= */

(() => {

    const CART_KEY = "perfil_store_cart";

    // Informe o WhatsApp oficial da loja.
    // Formato: 55 + DDD + número.
    const WHATSAPP_NUMBER = "5534999978776";


    /* =====================================
       FORMATAR PREÇO
    ===================================== */

    function formatPrice(value) {

        return Number(value).toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL"
        });

    }


    /* =====================================
       RECUPERAR CARRINHO
    ===================================== */

    function getCart() {

        try {

            const cart = JSON.parse(
                localStorage.getItem(CART_KEY) || "[]"
            );

            return Array.isArray(cart) ? cart : [];

        } catch (error) {

            console.error("Erro ao recuperar carrinho:", error);

            return [];

        }

    }


    /* =====================================
       SALVAR CARRINHO
    ===================================== */

    function saveCart(cart) {

        localStorage.setItem(
            CART_KEY,
            JSON.stringify(cart)
        );

        updateCartCount();

        renderCart();

    }


    /* =====================================
       ATUALIZAR CONTADOR
    ===================================== */

    function updateCartCount() {

        const cart = getCart();

        const totalQuantity = cart.reduce(
            (total, product) => total + product.quantity,
            0
        );

        const cartCount = document.getElementById("cartCount");

        if (cartCount) {

            cartCount.textContent = totalQuantity;

        }

    }


    /* =====================================
       NOTIFICAÇÃO
    ===================================== */

    let toastTimer;

    function showCartToast(message) {

        const toast = document.getElementById("toast");

        if (!toast) {

            alert(message);

            return;

        }

        toast.textContent = message;

        toast.classList.add("show", "visible", "is-visible");

        clearTimeout(toastTimer);

        toastTimer = setTimeout(() => {

            toast.classList.remove(
                "show",
                "visible",
                "is-visible"
            );

        }, 3000);

    }


    /* =====================================
       ADICIONAR PRODUTO
    ===================================== */

    function addToCart(product) {

        const price = Number(product.price);

        if (!product.slug || !product.name ||
            !Number.isFinite(price) || price < 0) {

            showCartToast("Produto inválido.");

            return false;

        }

        const size = product.size || "Único";

        const quantity = Math.max(
            1,
            Math.floor(Number(product.quantity) || 1)
        );

        const cart = getCart();

        const productId = `${product.slug}-${size}`;

        const existingProduct = cart.find(
            item => item.id === productId
        );

        if (existingProduct) {

            existingProduct.quantity += quantity;

        } else {

            cart.push({

                id: productId,

                slug: product.slug,

                name: product.name,

                price: price,

                image: product.image || "",

                size: size,

                color: product.color || "",

                quantity: quantity

            });

        }

        saveCart(cart);

        showCartToast("Produto adicionado à sacola!");

        return true;

    }


    /* =====================================
       ALTERAR QUANTIDADE
    ===================================== */

    function changeQuantity(productId, amount) {

        const cart = getCart();

        const product = cart.find(
            item => item.id === productId
        );

        if (!product) return;

        product.quantity = Math.max(
            1,
            product.quantity + amount
        );

        saveCart(cart);

    }


    /* =====================================
       REMOVER PRODUTO
    ===================================== */

    function removeProduct(productId) {

        const cart = getCart().filter(
            product => product.id !== productId
        );

        saveCart(cart);

        showCartToast("Produto removido da sacola.");

    }


    /* =====================================
       ESVAZIAR CARRINHO
    ===================================== */

    function clearCart() {

        if (!confirm("Deseja esvaziar sua sacola?")) {

            return;

        }

        saveCart([]);

        showCartToast("Sua sacola foi esvaziada.");

    }


    /* =====================================
       CRIAR ELEMENTOS HTML
    ===================================== */

    function createElement(tag, className, text) {

        const element = document.createElement(tag);

        if (className) {

            element.className = className;

        }

        if (text !== undefined) {

            element.textContent = text;

        }

        return element;

    }


    /* =====================================
       EXIBIR PRODUTOS DO CARRINHO
    ===================================== */

    function renderCart() {

        const cartItems = document.getElementById("cartItems");

        const cartEmpty = document.getElementById("cartEmpty");

        const cartContent = document.getElementById("cartContent");

        const cartItemsCount = document.getElementById("cartItemsCount");

        if (!cartItems || !cartEmpty || !cartContent) {

            return;

        }

        const cart = getCart();

        cartItems.replaceChildren();

        const totalQuantity = cart.reduce(
            (total, product) => total + product.quantity,
            0
        );

        if (cartItemsCount) {

            cartItemsCount.textContent =
                `${totalQuantity} ${totalQuantity === 1 ? "produto" : "produtos"} na sua sacola`;

        }

        cartEmpty.hidden = cart.length !== 0;

        cartContent.hidden = cart.length === 0;


        cart.forEach(product => {

            const item = createElement("article", "cart-item");


            // IMAGEM

            const imageContainer = createElement(
                "div",
                "cart-item-image"
            );

            const image = document.createElement("img");

            image.src = product.image ||
                "/static/images/products/logo-perfil-store.png";

            image.alt = product.name;

            image.loading = "lazy";

            imageContainer.appendChild(image);


            // INFORMAÇÕES

            const info = createElement(
                "div",
                "cart-item-info"
            );

            info.appendChild(
                createElement("h3", "", product.name)
            );

            info.appendChild(
                createElement("p", "", `Tamanho: ${product.size}`)
            );

            if (product.color) {

                info.appendChild(
                    createElement("p", "", `Cor: ${product.color}`)
                );

            }

            info.appendChild(
                createElement(
                    "p",
                    "",
                    `Valor unitário: ${formatPrice(product.price)}`
                )
            );


            // QUANTIDADE

            const quantity = createElement(
                "div",
                "cart-quantity"
            );

            const minus = createElement("button", "", "−");

            minus.type = "button";

            minus.setAttribute(
                "aria-label",
                "Diminuir quantidade"
            );

            minus.disabled = product.quantity <= 1;

            minus.addEventListener("click", () => {

                changeQuantity(product.id, -1);

            });

            const quantityValue = createElement(
                "span",
                "",
                product.quantity
            );

            const plus = createElement("button", "", "+");

            plus.type = "button";

            plus.setAttribute(
                "aria-label",
                "Aumentar quantidade"
            );

            plus.addEventListener("click", () => {

                changeQuantity(product.id, 1);

            });

            quantity.append(
                minus,
                quantityValue,
                plus
            );

            info.appendChild(quantity);


            // REMOVER PRODUTO

            const removeButton = createElement(
                "button",
                "cart-remove",
                "Remover"
            );

            removeButton.type = "button";

            removeButton.addEventListener("click", () => {

                removeProduct(product.id);

            });

            info.appendChild(removeButton);


            // PREÇO TOTAL DO PRODUTO

            const price = createElement(
                "div",
                "cart-item-price",
                formatPrice(product.price * product.quantity)
            );


            item.append(
                imageContainer,
                info,
                price
            );

            cartItems.appendChild(item);

        });


        // TOTAL DO PEDIDO

        const subtotal = cart.reduce(

            (total, product) =>
                total + product.price * product.quantity,

            0

        );

        const subtotalElement = document.getElementById("cartSubtotal");

        const totalElement = document.getElementById("cartTotal");

        if (subtotalElement) {

            subtotalElement.textContent = formatPrice(subtotal);

        }

        if (totalElement) {

            totalElement.textContent = formatPrice(subtotal);

        }

    }


    /* =====================================
       FINALIZAR PEDIDO PELO WHATSAPP
    ===================================== */

    function checkout() {

        const cart = getCart();

        if (cart.length === 0) {

            showCartToast("Sua sacola está vazia.");

            return;

        }

        if (!/^\d{12,15}$/.test(WHATSAPP_NUMBER)) {

            showCartToast(
                "WhatsApp da loja ainda não configurado."
            );

            return;

        }

        let message = "Olá, Perfil Store!\n\n";

        message += "Gostaria de realizar o seguinte pedido:\n\n";

        cart.forEach((product, index) => {

            message += `*${index + 1}. ${product.name}*\n`;

            message += `Tamanho: ${product.size}\n`;

            if (product.color) {

                message += `Cor: ${product.color}\n`;

            }

            message += `Quantidade: ${product.quantity}\n`;

            message += `Valor unitário: ${formatPrice(product.price)}\n`;

            message += `Subtotal: ${formatPrice(product.price * product.quantity)}\n\n`;

        });

        const total = cart.reduce(

            (sum, product) =>
                sum + product.price * product.quantity,

            0

        );

        message += `*TOTAL DOS PRODUTOS: ${formatPrice(total)}*\n\n`;

        message += "Gostaria de consultar as opções de pagamento e entrega.";

        const url = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(message)}`;

        window.open(
            url,
            "_blank",
            "noopener,noreferrer"
        );

    }


    /* =====================================
       INICIALIZAÇÃO
    ===================================== */

    function initCart() {

        updateCartCount();

        renderCart();

        const clearButton = document.getElementById("clearCart");

        const checkoutButton = document.getElementById("checkoutButton");

        if (clearButton) {

            clearButton.addEventListener("click", clearCart);

        }

        if (checkoutButton) {

            checkoutButton.addEventListener("click", checkout);

        }

    }


    // Disponibiliza o carrinho para as outras páginas.

    window.PerfilCart = {

        add: addToCart,

        get: getCart,

        remove: removeProduct,

        updateCount: updateCartCount

    };


    // Sincroniza o contador entre abas do navegador.

    window.addEventListener("storage", event => {

        if (event.key === CART_KEY) {

            updateCartCount();

            renderCart();

        }

    });


    if (document.readyState === "loading") {

        document.addEventListener(
            "DOMContentLoaded",
            initCart
        );

    } else {

        initCart();

    }

})();