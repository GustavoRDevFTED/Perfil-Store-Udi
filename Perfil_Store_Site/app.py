import os
import re
import unicodedata

from flask import Flask, render_template, abort, request, redirect, url_for

app = Flask(__name__)


CATEGORIES = {
    "camisetas": {
        "name": "Camisetas",
        "eyebrow": "ESSENCIAIS DO DIA A DIA",
        "description": "Modelagens versáteis e detalhes que fazem a diferença.",
        "has_size_filter": True,
        "sizes": ["P", "M", "G", "GG", "G1", "G2", "G3"],
        "products": [
            "Camiseta Branca A|X",
            "Camiseta Branca Dunlop",
            "Camiseta Bege Tommy Hilfiger",
            "Camiseta Verde Levi's",
            "Camiseta Verde Ellus",
            "Camiseta Verde Aramis",
            "Camiseta Verde Calvin Klein",
            "Camiseta Verde Tommy Hilfiger",
            "Camiseta Verde Claro Ralph Lauren",
            "Camiseta Verde Ralph Lauren",
            "Camiseta Amarelo Ralph Lauren",
            "Camiseta Azul Boss",
            "Camiseta Vermelha Boss",
            "Camiseta Vermelha Ralph Lauren",
            "Camiseta Cinza Armani",
            "Camiseta Bege Colcci",
            "Camiseta Branca Polo",
            "Camiseta Azul Claro Aramis",
            "Camiseta Azul Royal Boss",
            "Camiseta Preta Lacoste",
            "Camiseta Grafite Ralph Lauren",
            "Camiseta Marrom Ralph Lauren",
            "Camiseta Básica Cinza Grafite",
            "Camiseta Básica Branca",
            "Camiseta Branca Tommy Hilfiger",
            "Camiseta Branca TXC Estampa Verde",
            "Camiseta Branca TXC Estampa Preta",
            "Camiseta Branca Estampada Tommy Hilfiger",
            "Camiseta Adidas Off-White",
            "Camiseta Oversized Branca",
            "Camiseta Nike Just Do It Off-White",
            "Camiseta Oversized Off-White Texturizada",
            "Camiseta Polo Armani Exchange Preta",
            "Camiseta Polo BOSS Preta",
            "Camiseta Polo Bicolor Preta e Branca",
            "Camiseta Polo Colcci Vermelha",
            "Camiseta BOSS Off-White Tricolor",
            "Camiseta Hugo Boss Off-White Graphic",
            "Camiseta Levi's Preta Mini Logo",
            "Camiseta Tommy Hilfiger Preta Vintage",
            "Camiseta Tommy Hilfiger Preta EST. 1985",
            "Camiseta Diesel Vinho",
            "Camiseta Polo Boss Caramelo",
            "Camiseta Polo Grafite",
            "Camiseta Boss Preta Basic",
            "Camiseta Nike Amarela Brasil",
            "Camiseta Casablanca Branca",
            "Camiseta Levi's Bege",
            "Camiseta Diesel Bege",
            "Camiseta Armani Exchange Bege",
            "Camiseta Armani Exchange Branca",
            "Camiseta Armani Exchange Verde Militar",
        ]
    },
    "camisas": {
        "name": "Camisas",
        "eyebrow": "ELEGÂNCIA EM CADA DETALHE",
        "description": "Peças que transitam entre ocasiões com naturalidade.",
        "has_size_filter": False,
        "sizes": [],
        "products": [
            "Camisa Classic",
            "Camisa Linen",
            "Camisa Urban",
            "Camisa Premium"
        ]
    },
    "calcas": {
        "name": "Calças",
        "eyebrow": "CAIMENTO E PERSONALIDADE",
        "description": "Silhuetas contemporâneas e conforto.",
        "has_size_filter": True,
        "sizes": list(range(38, 54, 2)),
        "products": [
            "Calça Jeans Oputima Azul Claro",
            
        ]
    },
    "bermudas": {
        "name": "Bermudas",
        "eyebrow": "LEVEZA E VERSATILIDADE",
        "description": "Conforto e estilo para diferentes ocasiões.",
        "has_size_filter": True,
        "sizes": list(range(38, 50, 2)),
        "products": [
            "Bermuda Casual",
            "Bermuda Urban",
            "Bermuda Essential",
            "Bermuda Relaxed"
        ]
    },
    "bones": {
        "name": "Bonés",
        "eyebrow": "O DETALHE FINAL",
        "description": "Acessórios que completam sua composição.",
        "has_size_filter": False,
        "sizes": [],
        "products": [
            "Boné Classic",
            "Boné Minimal",
            "Boné Signature",
            "Boné Everyday"
        ]
    },
    "perfumes": {
        "name": "Perfumes",
        "eyebrow": "UMA ASSINATURA INESQUECÍVEL",
        "description": "Fragrâncias para expressar sua presença.",
        "has_size_filter": False,
        "sizes": [],
        "products": [
            "Essence Nº 01",
            "Essence Nº 02",
            "Signature Nº 01",
            "Signature Nº 02"
        ]
    }
}


COLORS = [
    {"name": "Preto", "hex": "#171717"},
    {"name": "Branco", "hex": "#F5F5F2"},
    {"name": "Cinza", "hex": "#929292"},
    {"name": "Bege", "hex": "#C8B99F"},
    {"name": "Marrom", "hex": "#76543B"},
    {"name": "Azul", "hex": "#263D62"},
    {"name": "Verde", "hex": "#53634D"}
]


def format_price(price):
    return (
        f"R$ {price:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def create_products(category_data, category_slug):

    products = []

    for index, name in enumerate(category_data["products"]):

        # =====================================
        # CAMISETAS PERSONALIZADAS
        # =====================================

        if category_slug == "camisetas" and index == 0:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-ax-p-frente.png",
                    "alt": "Camiseta Branca A|X - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-ax-p-costas.png",
                    "alt": "Camiseta Branca A|X - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-branca-ax-p",
                "name": "Camiseta Branca A|X",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue

        # =====================================
        # CAMISETA DUNLOP
        # =====================================

        if category_slug == "camisetas" and index == 1:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-dunlop-p-frente.png",
                    "alt": "Camiseta Branca Dunlop - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-dunlop-p-costas.png",
                    "alt": "Camiseta Branca Dunlop - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-branca-dunlop-p",
                "name": "Camiseta Branca Dunlop",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 2:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-bege-tommy-p-frente.png",
                    "alt": "Camiseta Bege Tommy Hilfiger - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-bege-tommy-p-costas.png",
                    "alt": "Camiseta Bege Tommy Hilfiger - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-bege-tommy-hilfiger-p",
                "name": "Camiseta Bege Tommy Hilfiger",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Bege",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 3:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-levis-p-frente.png",
                    "alt": "Camiseta Verde Levi's - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-levis-p-costas.png",
                    "alt": "Camiseta Verde Levi's - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-levis-p",
                "name": "Camiseta Verde Levi's",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA ELLUS
        # =====================================

        if category_slug == "camisetas" and index == 4:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-ellus-p-frente.png",
                    "alt": "Camiseta Verde Ellus - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-ellus-p-costas.png",
                    "alt": "Camiseta Verde Ellus - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-ellus-p",
                "name": "Camiseta Verde Ellus",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA ARAMIS
        # =====================================

        if category_slug == "camisetas" and index == 5:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-aramis-p-frente.png",
                    "alt": "Camiseta Verde Aramis - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-aramis-p-costas.png",
                    "alt": "Camiseta Verde Aramis - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-aramis-p",
                "name": "Camiseta Verde Aramis",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA CALVIN KLEIN
        # =====================================

        if category_slug == "camisetas" and index == 6:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-calvin-p-frente.png",
                    "alt": "Camiseta Verde Calvin Klein - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-calvin-p-costas.png",
                    "alt": "Camiseta Verde Calvin Klein - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-calvin-klein-p",
                "name": "Camiseta Verde Calvin Klein",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA TOMMY HILFIGER VERDE
        # =====================================

        if category_slug == "camisetas" and index == 7:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-tommy-p-frente.png",
                    "alt": "Camiseta Verde Tommy Hilfiger - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-tommy-p-costas.png",
                    "alt": "Camiseta Verde Tommy Hilfiger - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-tommy-hilfiger-p",
                "name": "Camiseta Verde Tommy Hilfiger",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA RALPH LAUREN VERDE CLARO
        # =====================================

        if category_slug == "camisetas" and index == 8:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-claro-ralph-p-frente.png",
                    "alt": "Camiseta Verde Claro Ralph Lauren - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-claro-ralph-p-costas.png",
                    "alt": "Camiseta Verde Claro Ralph Lauren - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-claro-ralph-lauren-p",
                "name": "Camiseta Verde Claro Ralph Lauren",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde claro",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA RALPH LAUREN VERDE
        # =====================================

        if category_slug == "camisetas" and index == 9:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-verde-ralph-p-frente.png",
                    "alt": "Camiseta Verde Ralph Lauren - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-verde-ralph-p-costas.png",
                    "alt": "Camiseta Verde Ralph Lauren - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-verde-ralph-lauren-p",
                "name": "Camiseta Verde Ralph Lauren",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA CALVIN KLEIN AMARELA
        # =====================================

        if category_slug == "camisetas" and index == 10:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-amarela-calvin-p-frente.png",
                    "alt": "Camiseta Amarela Calvin Klein - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-amarela-calvin-p-costas.png",
                    "alt": "Camiseta Amarela Calvin Klein - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-amarela-calvin-klein-p",
                "name": "Camiseta Amarela Calvin Klein",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Amarelo",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA AZUL BOSS
        # =====================================

        if category_slug == "camisetas" and index == 11:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-azul-boss-p-frente.png",
                    "alt": "Camiseta Azul BOSS - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-azul-boss-p-costas.png",
                    "alt": "Camiseta Azul BOSS - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-azul-boss-p",
                "name": "Camiseta Azul BOSS",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Azul",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA BOSS VERMELHA
        # =====================================

        if category_slug == "camisetas" and index == 12:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-vermelha-boss-p-frente.png",
                    "alt": "Camiseta Vermelha BOSS - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-vermelha-boss-p-costas.png",
                    "alt": "Camiseta Vermelha BOSS - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-vermelha-boss-p",
                "name": "Camiseta Vermelha BOSS",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
    
        # =====================================
        # CAMISETA RALPH LAUREN VERMELHA
        # =====================================

        if category_slug == "camisetas" and index == 13:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-vermelha-ralph-p-frente.png",
                    "alt": "Camiseta Vermelha Ralph Lauren - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-vermelha-ralph-p-costas.png",
                    "alt": "Camiseta Vermelha Ralph Lauren - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-vermelha-ralph-lauren-p",
                "name": "Camiseta Vermelha Ralph Lauren",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
            # =====================================
            # CAMISETA ARMANI CINZA
            # =====================================

        if category_slug == "camisetas" and index == 14:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-cinza-armani-p-frente.png",
                    "alt": "Camiseta Cinza Armani - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-cinza-armani-p-costas.png",
                    "alt": "Camiseta Cinza Armani - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-cinza-armani-p",
                "name": "Camiseta Cinza Armani",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Cinza",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA COLCCI BEGE
        # =====================================
        
        if category_slug == "camisetas" and index == 15:
        
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-bege-colcci-p-frente.png",
                    "alt": "Camiseta Colcci Bege - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-bege-colcci-p-costas.png",
                    "alt": "Camiseta Colcci Bege - Costas",
                    "label": "Costas"
                },
            ]   
        
            products.append({
                "slug": "camiseta-colcci-bege-p",
                "name": "Camiseta Colcci Bege",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Bege",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
        
            continue
        
        # =====================================
        # CAMISA POLO BRANCA
        # =====================================

        if category_slug == "camisetas" and index == 16:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-polo-p-frente.png",
                    "alt": "Camisa Polo Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-polo-p-costas.png",
                    "alt": "Camisa Polo Branca - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camisa-polo-branca-p",
                "name": "Camisa Polo Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISA POLO ARAMIS AZUL CLARO
        # =====================================

        if category_slug == "camisetas" and index == 17:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-azul-claro-aramis-p-frente.png",
                    "alt": "Camisa Polo Aramis Azul Claro - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-azul-claro-aramis-p-costas.png",
                    "alt": "Camisa Polo Aramis Azul Claro - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camisa-polo-azul-claro-aramis-p",
                "name": "Camisa Polo Aramis Azul Claro",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Azul Claro",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISA POLO BOSS AZUL ROYAL
        # =====================================

        if category_slug == "camisetas" and index == 18:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-azul-anil-boss-p-frente.png",
                    "alt": "Camisa Polo Boss Azul Royal - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-azul-anil-boss-p-costas.png",
                    "alt": "Camisa Polo Boss Azul Royal - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camisa-polo-azul-royal-boss-p",
                "name": "Camisa Polo Boss Azul Royal",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Azul Royal",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISA POLO LACOSTE PRETA
        # =====================================

        if category_slug == "camisetas" and index == 19:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-preta-lacoste-p-frente.png",
                    "alt": "Camisa Polo Lacoste Preta - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-preta-lacoste-p-costas.png",
                    "alt": "Camisa Polo Lacoste Preta - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camisa-polo-preta-lacoste-p",
                "name": "Camisa Polo Lacoste Preta",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISA POLO RALPH LAUREN CINZA GRAFITE
        # =====================================

        if category_slug == "camisetas" and index == 20:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-preta-polo-p-frente.png",
                    "alt": "Camisa Polo Ralph Lauren Cinza Grafite - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-preta-polo-p-costas.png",
                    "alt": "Camisa Polo Ralph Lauren Cinza Grafite - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camisa-polo-cinza-grafite-ralph-lauren-p",
                "name": "Camisa Polo Ralph Lauren Cinza Grafite",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Cinza",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISA POLO LISA CINZA GRAFITE
        # =====================================

        if category_slug == "camisetas" and index == 21:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-cinza-padrao-p-frente.png",
                    "alt": "Camisa Polo Lisa Cinza Grafite - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-cinza-padrao-p-costas.png",
                    "alt": "Camisa Polo Lisa Cinza Grafite - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camisa-polo-lisa-cinza-grafite-p",
                "name": "Camisa Polo Lisa Cinza Grafite",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Cinza",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA BÁSICA BRANCA
        # =====================================

        if category_slug == "camisetas" and index == 22:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-padrao-p-frente.png",
                    "alt": "Camiseta Básica Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-padrao-p-costas.png",
                    "alt": "Camiseta Básica Branca - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camiseta-basica-branca-p",
                "name": "Camiseta Básica Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
                # =====================================
        # CAMISETA TOMMY HILFIGER BRANCA LISTRADA
        # =====================================

        if category_slug == "camisetas" and index == 23:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-tommy-p-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Branca Listrada - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-tommy-p-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Branca Listrada - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camiseta-branca-listrada-tommy-hilfiger-p",
                "name": "Camiseta Tommy Hilfiger Branca Listrada",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA TXC BRANCA ESTAMPA VERDE
        # =====================================

        if category_slug == "camisetas" and index == 24:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-txc-p-frente.png",
                    "alt": "Camiseta TXC Branca Estampada Verde - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-txc-p-costas.png",
                    "alt": "Camiseta TXC Branca Estampada Verde - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camiseta-branca-txc-verde-p",
                "name": "Camiseta TXC Branca Estampada Verde",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA TXC BRANCA LOGO PRETO
        # =====================================

        if category_slug == "camisetas" and index == 25:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-preto-txc-p-frente.png",
                    "alt": "Camiseta TXC Branca Logo Preto - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-preto-txc-p-costas.png",
                    "alt": "Camiseta TXC Branca Logo Preto - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camiseta-branca-txc-preto-p",
                "name": "Camiseta TXC Branca Logo Preto",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA TOMMY HILFIGER BRANCA ESTAMPADA
        # =====================================

        if category_slug == "camisetas" and index == 26:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-estampada-tommy-p-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Branca Estampada - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-estamapada-tommy-p-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Branca Estampada - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camiseta-branca-tommy-stripes-p",
                "name": "Camiseta Tommy Hilfiger Branca Stripes",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        # =====================================
        # CAMISETA RALPH LAUREN OFF WHITE
        # =====================================

        if category_slug == "camisetas" and index == 27:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-bege-ralph-lauren-p-frente.png",
                    "alt": "Camiseta Ralph Lauren Off White - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-bege-ralph-lauren-p-costas.png",
                    "alt": "Camiseta Ralph Lauren Off White - Costas",
                    "label": "Costas"
                },
            ]

            products.append({
                "slug": "camiseta-off-white-ralph-lauren-p",
                "name": "Camiseta Ralph Lauren Off White",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Off White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 28:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-branca-adidas-frente.png",
                    "alt": "Camiseta Adidas Off-White - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-branca-adidas-costas.png",
                    "alt": "Camiseta Adidas Off-White - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-adidas-off-white",
                "name": "Camiseta Adidas Off-White",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 29:

            price = 110.00

            images = [
                {
                    "src": "images/products/camiseta-oversized-branca-frente.png",
                    "alt": "Camiseta Oversized Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-oversized-branca-costas.png",
                    "alt": "Camiseta Oversized Branca - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-oversized-branca",
                "name": "Camiseta Oversized Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 30:

            price = 110.00

            images = [
                {
                    "src": "images/products/camiseta-nike-just-do-it-off-white-frente.png",
                    "alt": "Camiseta Nike Just Do It Off-White - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-nike-just-do-it-off-white-costas.png",
                    "alt": "Camiseta Nike Just Do It Off-White - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-nike-just-do-it-off-white",
                "name": "Camiseta Nike Just Do It Off-White",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Off-White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 31:

            price = 110.00

            images = [
                {
                    "src": "images/products/camiseta-oversized-off-white-texturizada-frente.png",
                    "alt": "Camiseta Oversized Off-White Texturizada - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-oversized-off-white-texturizada-costas.png",
                    "alt": "Camiseta Oversized Off-White Texturizada - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-oversized-off-white-texturizada",
                "name": "Camiseta Oversized Off-White Texturizada",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Off-White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 32:

            price = 130.00

            images = [
                {
                    "src": "images/products/camisa-polo-armani-exchange-preta-frente.png",
                    "alt": "Camisa Polo Armani Exchange Preta - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-armani-exchange-preta-costas.png",
                    "alt": "Camisa Polo Armani Exchange Preta - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camisa-polo-armani-exchange-preta",
                "name": "Camisa Polo Armani Exchange Preta",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 33:

            price = 130.00

            images = [
                {
                    "src": "images/products/camisa-polo-boss-preta-frente.png",
                    "alt": "Camisa Polo BOSS Preta - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-boss-preta-costas.png",
                    "alt": "Camisa Polo BOSS Preta - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camisa-polo-boss-preta",
                "name": "Camisa Polo BOSS Preta",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 34:

            price = 130.00

            images = [
                {
                    "src": "images/products/camisa-polo-bicolor-preta-branca-frente.png",
                    "alt": "Camisa Polo Bicolor Preta e Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-bicolor-preta-branca-costas.png",
                    "alt": "Camisa Polo Bicolor Preta e Branca - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camisa-polo-bicolor-preta-branca",
                "name": "Camisa Polo Bicolor Preta e Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto e Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 34:

            price = 130.00

            images = [
                {
                    "src": "images/products/camisa-polo-colcci-vermelha-frente.png",
                    "alt": "Camisa Polo Colcci Vermelha - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-colcci-vermelha-costas.png",
                    "alt": "Camisa Polo Colcci Vermelha - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camisa-polo-colcci-vermelha",
                "name": "Camisa Polo Colcci Vermelha",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 35:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-boss-off-white-tricolor-frente.png",
                    "alt": "Camiseta BOSS Off-White Tricolor - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-boss-off-white-tricolor-costas.png",
                    "alt": "Camiseta BOSS Off-White Tricolor - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-boss-off-white-tricolor",
                "name": "Camiseta BOSS Off-White Tricolor",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Off-White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 36:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-hugo-boss-off-white-graphic-frente.png",
                    "alt": "Camiseta Hugo Boss Off-White Graphic - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-hugo-boss-off-white-graphic-costas.png",
                    "alt": "Camiseta Hugo Boss Off-White Graphic - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-hugo-boss-off-white-graphic",
                "name": "Camiseta Hugo Boss Off-White Graphic",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Off-White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 37:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-levis-preta-mini-logo-frente.png",
                    "alt": "Camiseta Levi's Preta Mini Logo - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-levis-preta-mini-logo-costas.png",
                    "alt": "Camiseta Levi's Preta Mini Logo - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-levis-preta-mini-logo",
                "name": "Camiseta Levi's Preta Mini Logo",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 38:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-tommy-hilfiger-preta-vintage-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Preta Vintage - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-tommy-hilfiger-preta-vintage-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Preta Vintage - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-tommy-hilfiger-preta-vintage",
                "name": "Camiseta Tommy Hilfiger Preta Vintage",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 39:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-tommy-hilfiger-preta-1985-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Preta EST. 1985 - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-tommy-hilfiger-preta-1985-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Preta EST. 1985 - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-tommy-hilfiger-preta-1985",
                "name": "Camiseta Tommy Hilfiger Preta EST. 1985",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 40:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-zara-preta-frente.png",
                    "alt": "Camiseta Zara Preta - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-zara-preta-costas.png",
                    "alt": "Camiseta Zara Preta - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-zara-preta",
                "name": "Camiseta Zara Preta Básica",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 41:

            price = 100.00

            images = [
                {
                    "src": "images/products/camiseta-diesel-vinho-frente.png",
                    "alt": "Camiseta Diesel Vinho - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-diesel-vinho-costas.png",
                    "alt": "Camiseta Diesel Vinho - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "camiseta-diesel-vinho",
                "name": "Camiseta Diesel Vinho",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vinho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 42:

            price = 100.00

            images = [
                {
                    "src": "images/products/polo-boss-caramelo-frente.png",
                    "alt": "Camisa Polo Boss Caramelo - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/polo-boss-caramelo-costas.png",
                    "alt": "Camisa Polo Boss Caramelo - Costas",
                    "label": "Costas"
                }
            ]

            products.append({
                "slug": "polo-boss-caramelo",
                "name": "Camisa Polo Boss Caramelo",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Caramelo",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })

            continue
        
        if category_slug == "camisetas" and index == 43:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/polo-grafite-frente.png",
                    "alt": "Camisa Polo Grafite - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/polo-grafite-costas.png",
                    "alt": "Camisa Polo Grafite - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "polo-grafite",
                "name": "Camiseta Polo Grafite",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Grafite",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 44:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-boss-preta-basic-frente.png",
                    "alt": "Camiseta Boss Preta Basic - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-boss-preta-basic-costas.png",
                    "alt": "Camiseta Boss Preta Basic - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-boss-preta-basic",
                "name": "Camiseta Boss Preta Basic",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 45:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-nike-amarela-brasil-frente.png",
                    "alt": "Camiseta Nike Amarela Brasil - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-nike-amarela-brasil-costas.png",
                    "alt": "Camiseta Nike Amarela Brasil - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-nike-amarela-brasil",
                "name": "Camiseta Nike Amarela Brasil",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Amarelo",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 46:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-casablanca-branca-frente.png",
                    "alt": "Camiseta Casablanca Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-casablanca-branca-costas.png",
                    "alt": "Camiseta Casablanca Branca - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-casablanca-branca",
                "name": "Camiseta Casablanca Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 47:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-levis-bege-frente.png",
                    "alt": "Camiseta Levi's Bege - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-levis-bege-costas.png",
                    "alt": "Camiseta Levi's Bege - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-levis-bege",
                "name": "Camiseta Levi's Bege",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Bege",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 48:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-diesel-bege-frente.png",
                    "alt": "Camiseta Diesel Bege - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-diesel-bege-costas.png",
                    "alt": "Camiseta Diesel Bege - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-diesel-bege",
                "name": "Camiseta Diesel Bege",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Bege",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 49:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-armani-bege-frente.png",
                    "alt": "Camiseta Armani Exchange Bege - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-armani-bege-costas.png",
                    "alt": "Camiseta Armani Exchange Bege - Costas",
                    "label": "Costas"
                }
            ]
            products.append({
                "slug": "camiseta-armani-bege",
                "name": "Camiseta Armani Exchange Bege",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Bege",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 50:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-armani-branca-frente.png",
                    "alt": "Camiseta Armani Exchange Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-armani-branca-costas.png",
                    "alt": "Camiseta Armani Exchange Branca - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-armani-branca",
                "name": "Camiseta Armani Exchange Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branca",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 51:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-armani-verde-militar-frente.png",
                    "alt": "Camiseta Armani Exchange Verde Militar - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-armani-verde-militar-costas.png",
                    "alt": "Camiseta Armani Exchange Verde Militar - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-armani-verde-militar",
                "name": "Camiseta Armani Exchange Verde Militar",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde Militar",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 52:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-ralph-lauren-marrom-frente.png",
                    "alt": "Camiseta Ralph Lauren Marrom - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-ralph-lauren-marrom-costas.png",
                    "alt": "Camiseta Ralph Lauren Marrom - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-ralph-lauren-marrom",
                "name": "Camiseta Ralph Lauren Marrom",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Marrom",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 53:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-tommy-vermelha-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Vermelha - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-tommy-vermelha-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Vermelha - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-tommy-vermelha",
                "name": "Camiseta Tommy Hilfiger Vermelha",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 54:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-tommy-vermelha-listrada-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Vermelha Listrada - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-tommy-vermelha-listrada-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Vermelha Listrada - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-tommy-vermelha-listrada",
                "name": "Camiseta Tommy Hilfiger Vermelha Listrada",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 55:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-txc-vermelha-frente.png",
                    "alt": "Camiseta TXC Vermelha - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-txc-vermelha-costas.png",
                    "alt": "Camiseta TXC Vermelha - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-txc-vermelha",
                "name": "Camiseta TXC Vermelha",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 56:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-ralph-lauren-vermelha-frente.png",
                    "alt": "Camiseta Ralph Lauren Vermelha - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-ralph-lauren-vermelha-costas.png",
                    "alt": "Camiseta Ralph Lauren Vermelha - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-ralph-lauren-vermelha",
                "name": "Camiseta Ralph Lauren Vermelha",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Vermelho",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 57:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-tommy-verde-oliva-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Verde Oliva - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-tommy-verde-oliva-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Verde Oliva - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-tommy-verde-oliva",
                "name": "Camiseta Tommy Hilfiger Verde Oliva",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde Oliva",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 58:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-tommy-verde-mescla-frente.png",
                    "alt": "Camiseta Tommy Hilfiger Verde Mescla - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-tommy-verde-mescla-costas.png",
                    "alt": "Camiseta Tommy Hilfiger Verde Mescla - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-tommy-verde-mescla",
                "name": "Camiseta Tommy Hilfiger Verde Mescla",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde Mescla",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 59:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-lacoste-bege-clara-frente.png",
                    "alt": "Camiseta Lacoste Bege Clara - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-lacoste-bege-clara-costas.png",
                    "alt": "Camiseta Lacoste Bege Clara - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-lacoste-bege-clara",
                "name": "Camiseta Lacoste Bege Clara",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Bege",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 60:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-txc-preta-estampada-frente.png",
                    "alt": "Camiseta TXC Preta Estampada - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-txc-preta-estampada-costas.png",
                    "alt": "Camiseta TXC Preta Estampada - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-txc-preta-estampada",
                "name": "Camiseta TXC Preta Estampada",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 61:
            price = 100.00
            images = [
                {
                    "src": "images/products/camiseta-txc-preta-basic-frente.png",
                    "alt": "Camiseta TXC Preta Basic - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-txc-preta-basic-costas.png",
                    "alt": "Camiseta TXC Preta Basic - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-txc-preta-basic",
                "name": "Camiseta TXC Preta Basic",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 62:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-preta-estampada-frente.png",
                    "alt": "Camiseta Preta Estampada - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-preta-estampada-costas.png",
                    "alt": "Camiseta Preta Estampada - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-preta-estampada",
                "name": "Camiseta Preta Estampada",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 63:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-lacoste-preta-frente.png",
                    "alt": "Camiseta Lacoste Preta - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-lacoste-preta-costas.png",
                    "alt": "Camiseta Lacoste Preta - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-lacoste-preta",
                "name": "Camiseta Lacoste Preta",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 64:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camisa-polo-fred-perry-branca-frente.png",
                    "alt": "Camisa Polo Fred Perry Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-fred-perry-branca-costas.png",
                    "alt": "Camisa Polo Fred Perry Branca - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camisa-polo-fred-perry-branca",
                "name": "Camisa Polo Fred Perry Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 65:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camisa-polo-armani-exchange-off-white-frente.png",
                    "alt": "Camisa Polo Armani Exchange Off-White - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-armani-exchange-off-white-costas.png",
                    "alt": "Camisa Polo Armani Exchange Off-White - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camisa-polo-armani-exchange-off-white",
                "name": "Camisa Polo Armani Exchange Off-White",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Off-White",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 66:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camisa-polo-aramis-verde-frente.png",
                    "alt": "Camisa Polo Aramis Verde - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camisa-polo-aramis-verde-costas.png",
                    "alt": "Camisa Polo Aramis Verde - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camisa-polo-aramis-verde",
                "name": "Camisa Polo Aramis Verde",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Verde",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 67:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-regata-the-north-face-preta-frente.png",
                    "alt": "Camiseta Regata The North Face Preta - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-regata-the-north-face-preta-costas.png",
                    "alt": "Camiseta Regata The North Face Preta - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-regata-the-north-face-preta",
                "name": "Camiseta Regata The North Face Preta",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Preto",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 68:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-regata-jordan-branca-frente.png",
                    "alt": "Camiseta Regata Jordan Branca - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-regata-jordan-branca-costas.png",
                    "alt": "Camiseta Regata Jordan Branca - Costas",
                    "label": "Costas"
                }
            ]
            products.append({
                "slug": "camiseta-regata-jordan-branca",
                "name": "Camiseta Regata Jordan Branca",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Branco",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        if category_slug == "camisetas" and index == 69:
            
            price = 100.00
            
            images = [
                {
                    "src": "images/products/camiseta-nike-just-do-it-amarela-frente.png",
                    "alt": "Camiseta Nike Just Do It Amarela - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/camiseta-nike-just-do-it-amarela-costas.png",
                    "alt": "Camiseta Nike Just Do It Amarela - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "camiseta-nike-just-do-it-amarela",
                "name": "Camiseta Nike Just Do It Amarela",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Amarelo",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        # Calças #
        
        if category_slug == "calcas" and index == 0:
            
            price = 150.00
            
            images = [
                {
                    "src": "images/products/calca-jeans-oputima-azul-claro-frente.png",
                    "alt": "Calça Jeans Oputima Azul Claro - Frente",
                    "label": "Frente"
                },
                {
                    "src": "images/products/calca-jeans-oputima-azul-claro-costas.png",
                    "alt": "Calça Jeans Oputima Azul Claro - Costas",
                    "label": "Costas"
                }
            ]
            
            products.append({
                "slug": "calca-jeans-oputima-azul-claro",
                "name": "Calça Jeans Oputima Azul Claro",
                "category": category_data["name"],
                "price": price,
                "price_label": format_price(price),
                "color": "Azul Claro",
                "sizes": category_data["sizes"],
                "discount": 0,
                "is_new": True,
                "tag": "NOVO",
                "image": images[0]["src"],
                "images": images
            })
            
            continue
        
        # =====================================
        # DEMAIS PRODUTOS
        # =====================================

        price = 149.90 + (index * 50)

        products.append({
            "slug": f"{category_slug}-{index + 1}",
            "name": name,
            "category": category_data["name"],
            "price": price,
            "price_label": format_price(price),
            "color": COLORS[index % len(COLORS)]["name"],
            "sizes": category_data["sizes"],
            "discount": 10 if index == 0 else 0,
            "is_new": index == 0,
            "tag": "NOVO" if index == 0 else "",
            "image": None,
            "images": []
        })

    return products

def get_all_products():

    products = []

    for category_slug, category_data in CATEGORIES.items():
        products.extend(
            create_products(category_data, category_slug)
        )

    return products


@app.context_processor
def inject_categories():

    return {
        "nav_categories": [
            {
                "slug": slug,
                "name": data["name"]
            }
            for slug, data in CATEGORIES.items()
        ]
    }


# =====================================
# PESQUISA DO CATÁLOGO
# =====================================

def normalize_search(value):
    value = unicodedata.normalize("NFKD", str(value or "").casefold())
    value = "".join(c for c in value if not unicodedata.combining(c))
    value = re.sub(r"\ba\s*[|/.-]\s*x\b", "ax", value)
    value = value.replace("'", "")
    return " ".join(re.findall(r"[a-z0-9]+", value))


SEARCH_ALIASES = [
    ({"ax", "aix"}, "ax aix armani exchange"),
    ({"calvin", "klein"}, "ck calvin klein"),
    ({"boss"}, "hugo boss"),
    ({"tommy"}, "tommy hilfiger"),
    ({"ralph"}, "ralph lauren"),
]


def search_products(query):
    terms = normalize_search(query).split()
    if not terms:
        return []

    results = []
    for product in get_all_products():
        text = normalize_search(" ".join(str(product.get(field, "") or "")
            for field in ("name", "slug", "category", "color", "brand", "description")))
        words = set(text.split())
        for triggers, aliases in SEARCH_ALIASES:
            if triggers & words:
                text += " " + aliases
        words = text.split()
        if all(any(word == term or (len(term) >= 3 and word.startswith(term))
                   for word in words) for term in terms):
            results.append(product)
    return results


@app.route("/pesquisa")
def search():
    query = request.args.get("q", "").strip()[:100]
    return render_template("search.html", query=query,
                           products=search_products(query))


@app.route("/")
def home():

    if "q" in request.args:
        return redirect(url_for("search", q=request.args.get("q", "")[:100]))

    products = [
        {
            "name": "Peça essencial 01",
            "category": "Coleção essencial",
            "price": "R$ 0,00",
            "tag": "NOVO",
            "image": None
        },
        {
            "name": "Peça essencial 02",
            "category": "Coleção essencial",
            "price": "R$ 0,00",
            "tag": "",
            "image": None
        },
        {
            "name": "Peça essencial 03",
            "category": "Coleção essencial",
            "price": "R$ 0,00",
            "tag": "DESTAQUE",
            "image": None
        },
        {
            "name": "Peça essencial 04",
            "category": "Coleção essencial",
            "price": "R$ 0,00",
            "tag": "",
            "image": None
        }
    ]

    return render_template(
        "index.html",
        products=products
    )


@app.route("/categoria/<slug>")
def category(slug):

    category_data = CATEGORIES.get(slug)

    if category_data is None:
        abort(404)

    products = create_products(category_data, slug)

    return render_template(
        "category.html",
        category=category_data,
        products=products,
        active_slug=slug,
        has_size_filter=category_data["has_size_filter"],
        sizes=category_data["sizes"],
        colors=COLORS
    )


@app.route("/produto/<slug>")
def product_detail(slug):

    products = get_all_products()

    product = next(
        (item for item in products if item["slug"] == slug),
        None
    )

    if product is None:
        abort(404)

    return render_template(
        "product.html",
        product=product
    )

# =====================================
# CARRINHO DE COMPRAS
# =====================================

@app.route("/carrinho")
def cart():

    return render_template("cart.html")

@app.errorhandler(404)
def not_found(error):
    return render_template("404.html"), 404

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port, debug=False)