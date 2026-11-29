/* ==================================================
   PERFIL STORE — JAVASCRIPT PRINCIPAL
================================================== */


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


/* ABRIR AO PASSAR O MOUSE */

collectionDropdown?.addEventListener("mouseenter", () => {

    if (!desktopMedia.matches) return;

    openCollectionMenu();

});


/* FECHAR AO RETIRAR O MOUSE */

collectionDropdown?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    collectionCloseTimer = window.setTimeout(() => {

        closeCollectionMenu();

    }, 180);

});


/* MANTER ABERTO SOBRE O PAINEL */

collectionMenu?.addEventListener("mouseenter", () => {

    window.clearTimeout(collectionCloseTimer);

});


collectionMenu?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    collectionCloseTimer = window.setTimeout(() => {

        closeCollectionMenu();

    }, 180);

});


/* ABERTURA POR CLIQUE */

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


/* NAVEGAÇÃO POR TECLADO */

collectionDropdown?.addEventListener("focusout", (event) => {

    if (!collectionDropdown.contains(event.relatedTarget)) {

        closeCollectionMenu();

    }

});


/* ==================================================
   05. MEGA MENU — CATEGORIAS
================================================== */


/* ABRIR AO PASSAR O MOUSE */

megaDropdown?.addEventListener("mouseenter", () => {

    if (!desktopMedia.matches) return;

    openCategoriesMenu();

});


/* FECHAR AO RETIRAR O MOUSE */

megaDropdown?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    categoriesCloseTimer = window.setTimeout(() => {

        closeCategoriesMenu();

    }, 180);

});


/* MANTER ABERTO SOBRE O PAINEL */

megaMenu?.addEventListener("mouseenter", () => {

    window.clearTimeout(categoriesCloseTimer);

});


megaMenu?.addEventListener("mouseleave", () => {

    if (!desktopMedia.matches) return;

    categoriesCloseTimer = window.setTimeout(() => {

        closeCategoriesMenu();

    }, 180);

});


/* ABERTURA POR CLIQUE */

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


/* NAVEGAÇÃO POR TECLADO */

megaDropdown?.addEventListener("focusout", (event) => {

    if (!megaDropdown.contains(event.relatedTarget)) {

        closeCategoriesMenu();

    }

});


/* ==================================================
   06. NAVEGAÇÃO E FECHAMENTO AUTOMÁTICO
================================================== */


/* FECHAR AO SELECIONAR UM LINK */

mainNav?.querySelectorAll("a").forEach((link) => {

    link.addEventListener("click", () => {

        closeAllMegaMenus();
        closeMobileMenu();

    });

});


/* FECHAR AO PASSAR SOBRE OUTROS LINKS */

mainNav?.querySelectorAll(":scope > a.nav-link").forEach((link) => {

    link.addEventListener("mouseenter", () => {

        if (desktopMedia.matches) {

            closeAllMegaMenus();

        }

    });

});


/* FECHAR AO CLICAR FORA */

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


/* FECHAR AO ALTERAR O TAMANHO DA TELA */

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
   08. SACOLA DE COMPRAS
================================================== */

let bagCount = 0;

const bagCounter = document.querySelector(
    "#cartCount, .cart-count, .bag-count"
);

const cartLink = document.querySelector("#cartLink");


/* ATUALIZAR CONTADOR */

function updateBagCounter() {

    if (bagCounter) {

        bagCounter.textContent = String(bagCount);

    }

}


updateBagCounter();


/* ADICIONAR PRODUTOS */

document.querySelectorAll(".quick-add").forEach((button) => {

    button.addEventListener("click", (event) => {

        event.preventDefault();
        event.stopPropagation();

        bagCount += 1;

        updateBagCounter();

        const productName = button.dataset.product || "Produto";

        showToast(
            `${productName} foi adicionado à sacola.`
        );

    });

});


/* CLIQUE NA SACOLA */

cartLink?.addEventListener("click", (event) => {

    event.preventDefault();

    if (bagCount === 0) {

        showToast("Sua sacola está vazia.");

    } else if (bagCount === 1) {

        showToast("Você possui 1 produto na sacola.");

    } else {

        showToast(
            `Você possui ${bagCount} produtos na sacola.`
        );

    }

});


/* ==================================================
   09. NOTIFICAÇÕES — TOAST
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
   10. NEWSLETTER
================================================== */

const newsletterForm = document.querySelector(
    "#newsletterForm"
);


newsletterForm?.addEventListener("submit", (event) => {

    event.preventDefault();

    const email = document.querySelector("#email");

    const message = document.querySelector(
        "#newsletterMessage"
    );

    if (!email?.checkValidity()) {

        email?.reportValidity();

        return;

    }

    if (message) {

        message.textContent =
            "Cadastro demonstrativo recebido. A integração de e-mail será configurada futuramente.";

    }

    event.currentTarget.reset();

});


/* ==================================================
   11. ORDENAÇÃO DOS PRODUTOS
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


    /* ATUALIZAR GRID */

    cards.forEach((card) => {

        categoryGrid.appendChild(card);

    });

});