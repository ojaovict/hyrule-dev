link = {"nome": "Link", "corações": 3, "rupees": 100}
inventario = {"Traveler's Sword", "Wooden Shield", "Maçã", "Carne"}
receitas = {
    ("Maçã", "Carne"): "Espeto de Carne",
    ("Maçã", "Maçã"): "Maçã cozida"
}
def comer(item):
    if item in inventario:
        inventario.remove(item)
        link["corações"] += 1
        print(f"Link comeu {item} e agora tem {link['corações']} corações!")
    else:
        print(f"Não ha {item} no inventário")
comer("Maçã")
comer("Maçã")


def cozinhar(ingrediente1, ingrediente2):
    combinação = (ingrediente1, ingrediente2)
    if combinação in receitas:
        prato = receitas[combinação]
        print(f"Link fez {prato}")
    else:
        print("Comida duvidosa!")


cozinhar("Maçã", "Carne")
cozinhar("Maçã", "Maçã")
