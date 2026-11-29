/* ==================================================
   PERFIL STORE — JAVASCRIPT PRINCIPAL
================================================== */

"use strict";


/* ==================================================
   01. ELEMENTOS DO CABEÇALHO
================================================== */

const menuToggle = document.querySelector("#menuToggle");
const mainNav = document.querySelector("#mainNav");

const collectionDropdown = document.querySelector("#collectionDropdown");
const collectionTrigger = document.querySelector("#collectionTrigger");
const collectionMenu = document.querySelector("#collectionMenu");

const megaDropdown = document.querySelector("#megaDropdown");
const megaTrigger = document.querySelector("#megaTrigger");
const megaMenu = document.querySelector("#megaMenu");

const searchToggle = document.querySelector("#searchToggle");
const searchPanel = document.querySelector("#searchPanel");
const searchInput = document.querySelector("#searchInput");

const cartLink = document.querySelector("#cartLink");

const desktopMedia = window.matchMedia(
    "(min-width: 769px) and (hover: hover) and (pointer: fine)"
);


/* ==================================================
   02. MENU MOBILE
================================================== */

menuToggle?.addEventListener("click", () => {

    if (!mainNav) return;

    const isOpen = mainNav.classList.toggle("open");

    menuToggle.setAttribute(
        "aria-expanded",
        String(isOpen)
    );

    menuToggle.setAttribute(
        "aria-label",
        isOpen ? "Fechar menu" : "Abrir menu"
    );

    if (!isOpen) {

        closeCollectionMenu();
        closeCategoriesMenu();

    } else {

        closeSearchPanel();

    }

});


function closeMobileMenu() {

    mainNav?.classList.remove("open");

    menuToggle?.setAttribute("aria-expanded", "false");
    menuToggle?.setAttribute("aria-label", "Abrir menu");

}


/* ==================================================
   03. CONTROLE DOS MEGA MENUS
================================================== */

let collectionCloseTimer;
let categoriesCloseTimer;


/* ABRIR COLEÇÃO */

function openCollectionMenu() {

    if (!collectionDropdown || !collectionTrigger) return;

    window.clearTimeout(collectionCloseTimer);

    closeCategoriesMenu();
    closeSearchPanel();

    collectionDropdown.classList.add("is-open");

    collectionTrigger.setAttribute(
        "aria-expanded",
        "true"
    );

}


/* FECHAR COLEÇÃO */

function closeCollectionMenu() {

    window.clearTimeout(collectionCloseTimer);

    collectionDropdown?.classList.remove("is-open");

    collectionTrigger?.setAttribute(
        "aria-expanded",
        "false"
    );

}


/* ABRIR CATEGORIAS */

function openCategoriesMenu() {

    if (!megaDropdown || !megaTrigger) return;

    window.clearTimeout(categoriesCloseTimer);

    closeCollectionMenu();
    closeSearchPanel();

    megaDropdown.classList.add("is-open");
    megaDropdown.classList.add("open");

    megaTrigger.setAttribute(
        "aria-expanded",
        "true"
    );

}


/* FECHAR CATEGORIAS */

function closeCategoriesMenu() {

    window.clearTimeout(categoriesCloseTimer);

    megaDropdown?.classList.remove("is-open");
    megaDropdown?.classList.remove("open");

    megaTrigger?.setAttribute(
        "aria-expanded",
        "false"
    );

}


/* FECHAR TODOS OS MEGA MENUS */

function closeAllMegaMenus() {

    closeCollectionMenu();
    closeCategoriesMenu();

}


/* ==================================================
   04. MEGA MENU — COLEÇÃO
================================================== */

collectionDropdown?.addEventListener("mouseenter", () => {

    if (!desktopMedia.matches) return;

    openCollectionMenu();

});


collectionDropdown?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    collectionCloseTimer = window.setTimeout(() => {

        closeCollectionMenu();

    }, 180);

});


collectionMenu?.addEventListener("mouseenter", () => {

    window.clearTimeout(collectionCloseTimer);

});


collectionMenu?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    collectionCloseTimer = window.setTimeout(() => {

        closeCollectionMenu();

    }, 180);

});


collectionTrigger?.addEventListener("click", (event) => {

    event.preventDefault();
    event.stopPropagation();

    const isOpen = collectionDropdown?.classList.contains(
        "is-open"
    );

    if (isOpen) {

        closeCollectionMenu();

    } else {

        openCollectionMenu();

    }

});


collectionDropdown?.addEventListener("focusout", (event) => {

    if (!collectionDropdown.contains(event.relatedTarget)) {

        closeCollectionMenu();

    }

});


/* ==================================================
   05. MEGA MENU — CATEGORIAS
================================================== */

megaDropdown?.addEventListener("mouseenter", () => {

    if (!desktopMedia.matches) return;

    openCategoriesMenu();

});


megaDropdown?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    categoriesCloseTimer = window.setTimeout(() => {

        closeCategoriesMenu();

    }, 180);

});


megaMenu?.addEventListener("mouseenter", () => {

    window.clearTimeout(categoriesCloseTimer);

});


megaMenu?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    categoriesCloseTimer = window.setTimeout(() => {

        closeCategoriesMenu();

    }, 180);

});


megaTrigger?.addEventListener("click", (event) => {

    event.preventDefault();
    event.stopPropagation();

    const isOpen = megaDropdown?.classList.contains(
        "is-open"
    );

    if (isOpen) {

        closeCategoriesMenu();

    } else {

        openCategoriesMenu();

    }

});


megaDropdown?.addEventListener("focusout", (event) => {

    if (!megaDropdown.contains(event.relatedTarget)) {

        closeCategoriesMenu();

    }

});


/* ==================================================
   06. NAVEGAÇÃO E FECHAMENTO AUTOMÁTICO
================================================== */

mainNav?.querySelectorAll("a").forEach((link) => {

    link.addEventListener("click", () => {

        closeAllMegaMenus();
        closeMobileMenu();

    });

});


mainNav?.querySelectorAll(":scope > a.nav-link").forEach((link) => {

    link.addEventListener("mouseenter", () => {

        if (desktopMedia.matches) {

            closeAllMegaMenus();

        }

    });

});


document.addEventListener("click", (event) => {

    if (!collectionDropdown?.contains(event.target)) {

        closeCollectionMenu();

    }

    if (!megaDropdown?.contains(event.target)) {

        closeCategoriesMenu();

    }

    if (
        !searchPanel?.contains(event.target) &&
        !searchToggle?.contains(event.target)
    ) {

        closeSearchPanel();

    }

    if (
        !mainNav?.contains(event.target) &&
        !menuToggle?.contains(event.target)
    ) {

        closeMobileMenu();

    }

});


/* FECHAR COM A TECLA ESC */

document.addEventListener("keydown", (event) => {

    if (event.key !== "Escape") return;

    if (collectionDropdown?.classList.contains("is-open")) {

        closeCollectionMenu();
        collectionTrigger?.focus();

        return;

    }

    if (megaDropdown?.classList.contains("is-open")) {

        closeCategoriesMenu();
        megaTrigger?.focus();

        return;

    }

    if (searchPanel?.classList.contains("is-open")) {

        closeSearchPanel();
        searchToggle?.focus();

        return;

    }

    if (mainNav?.classList.contains("open")) {

        closeMobileMenu();
        menuToggle?.focus();

    }

});


desktopMedia.addEventListener("change", () => {

    closeAllMegaMenus();
    closeMobileMenu();
    closeSearchPanel();

});


/* ==================================================
   07. PAINEL DE PESQUISA
================================================== */

searchToggle?.setAttribute("aria-expanded", "false");
searchToggle?.setAttribute("aria-controls", "searchPanel");


function openSearchPanel() {

    if (!searchPanel) return;

    closeAllMegaMenus();
    closeMobileMenu();

    searchPanel.classList.add("open");
    searchPanel.classList.add("is-open");

    searchToggle?.setAttribute(
        "aria-expanded",
        "true"
    );

    window.requestAnimationFrame(() => {

        searchInput?.focus();

    });

}


function closeSearchPanel() {

    searchPanel?.classList.remove("open");
    searchPanel?.classList.remove("is-open");

    searchToggle?.setAttribute(
        "aria-expanded",
        "false"
    );

}


searchToggle?.addEventListener("click", (event) => {

    event.preventDefault();
    event.stopPropagation();

    const isOpen = searchPanel?.classList.contains(
        "is-open"
    );

    if (isOpen) {

        closeSearchPanel();

    } else {

        openSearchPanel();

    }

});


/* ==================================================
   08. ENVIO DA PESQUISA
================================================== */

const searchForm = document.querySelector(".search-form");


searchForm?.addEventListener("submit", (event) => {

    const query = searchInput?.value.trim() || "";

    if (!query) {

        event.preventDefault();

        showToast("Digite o nome de um produto ou marca.");

        searchInput?.focus();

        return;

    }

    searchInput.value = query;

    /*
        O formulário será enviado normalmente
        para a rota configurada no base.html.

        Não utilizar preventDefault() aqui
        quando a pesquisa for válida.
    */

});


/* ==================================================
   09. SACOLA DE COMPRAS
================================================== */

/*
    Todo o gerenciamento da sacola é realizado
    pelo arquivo cart.js.

    Chave utilizada:
    perfil_store_cart

    Não criar contadores independentes.
*/


/* ABRIR PÁGINA DO CARRINHO */

cartLink?.addEventListener("click", () => {

    closeAllMegaMenus();
    closeMobileMenu();
    closeSearchPanel();

    /*
        Não utilizar event.preventDefault().

        O navegador seguirá normalmente
        o href definido no base.html.
    */

});


/* ATUALIZAR CONTADOR REAL */

document.addEventListener("DOMContentLoaded", () => {

    if (
        window.PerfilCart &&
        typeof window.PerfilCart.updateCount === "function"
    ) {

        window.PerfilCart.updateCount();

    }

});


/* ATUALIZAR AO RETORNAR PARA A PÁGINA */

window.addEventListener("pageshow", () => {

    if (
        window.PerfilCart &&
        typeof window.PerfilCart.updateCount === "function"
    ) {

        window.PerfilCart.updateCount();

    }

});


/* ==================================================
   10. COMPRA RÁPIDA
================================================== */

document.querySelectorAll(".quick-add").forEach((button) => {

    button.addEventListener("click", (event) => {

        event.preventDefault();
        event.stopPropagation();


        /* LOCALIZAR CARD DO PRODUTO */

        const productCard = button.closest(".product-card");


        /* LOCALIZAR LINK DO PRODUTO */

        const productUrl =
            button.dataset.url ||
            button.dataset.productUrl ||
            productCard?.dataset.url ||
            productCard?.querySelector(
                "a.product-image, a.product-name, a.product-link"
            )?.getAttribute("href") ||
            productCard?.querySelector(
                'a[href*="/produto/"], a[href*="/product/"]'
            )?.getAttribute("href");


        /*
            Encaminhar para os detalhes do produto,
            permitindo escolher tamanho e quantidade.
        */

        if (productUrl && productUrl !== "#") {

            window.location.href = productUrl;

            return;

        }


        showToast(
            "Abra os detalhes do produto para adicioná-lo à sacola."
        );

    });

});


/* ==================================================
   11. NOTIFICAÇÕES — TOAST
================================================== */

const toast = document.querySelector("#toast");

let toastTimeout;


function showToast(message) {

    if (!toast) return;

    toast.textContent = message;

    toast.classList.add("show");

    window.clearTimeout(toastTimeout);

    toastTimeout = window.setTimeout(() => {

        toast.classList.remove("show");

    }, 2600);

}


/* ==================================================
   12. NEWSLETTER
================================================== */

/*
    O formulário de newsletter agora é controlado
    exclusivamente pelo arquivo newsletter.js.

    O evento demonstrativo anterior foi removido
    para evitar conflitos e cadastros falsos.
*/


/* ==================================================
   13. ORDENAÇÃO DOS PRODUTOS
================================================== */

const sortProducts = document.querySelector("#sortProducts");

const categoryGrid = document.querySelector("#categoryGrid");

const originalProductOrder = categoryGrid
    ? [...categoryGrid.querySelectorAll(".product-card")]
    : [];


sortProducts?.addEventListener("change", () => {

    if (!categoryGrid) return;

    const cards = [...originalProductOrder];

    const selectedOption = sortProducts.value;


    /* ORDEM ALFABÉTICA */

    if (selectedOption === "name") {

        cards.sort((a, b) => {

            return (a.dataset.name || "").localeCompare(
                b.dataset.name || "",
                "pt-BR"
            );

        });

    }


    /* MENOR PREÇO */

    if (selectedOption === "price-asc") {

        cards.sort((a, b) => {

            return Number(a.dataset.price || 0) -
                   Number(b.dataset.price || 0);

        });

    }


    /* MAIOR PREÇO */

    if (selectedOption === "price-desc") {

        cards.sort((a, b) => {

            return Number(b.dataset.price || 0) -
                   Number(a.dataset.price || 0);

        });

    }


    /* ATUALIZAR GRID */

    cards.forEach((card) => {

        categoryGrid.appendChild(card);

    });

});