import json

from rota import selecionar_perfil


DICIONARIO_CATEGORIAS = {
    "Solo": "SOLO (SOBREVIVENCIA SOLITARIA)",
    "Exploration": "EXPLORACAO E SOBREVIVENCIA",
    "Building": "CONSTRUCAO",
    "Resources": "RECURSOS E COLETA",
    "Wood": "MADEIRAS E CARPINTARIA",
    "Stone": "PEDRAS E ALVENARIA",
    "Bone": "ITENS DE OSSO",
    "Crafting": "BANCADAS DE CRIACAO",
    "Armor": "ARMADURAS",
    "Interior": "DECORACAO INTERNA",
    "Concrete": "CONCRETO",
    "Glass": "VIDRO",
    "Animal": "ANIMAIS E DOMESTICACAO",
    "Mission": "MISSOES",
    "Exotic": "EXOTICOS",
    "Water": "AGUA E HIDRATACAO",
    "Food": "COMIDA E ALIMENTACAO",
    "Geral": "GERAL E UTILIDADES DIVERSAS",
}

DICIONARIO_TALENTOS = {
    "Stone_Knife": "Faca de Pedra",
    "Campfire": "Fogueira",
    "Bed_Roll": "Saco de Dormir",
    "Water_Purifier_T1": "Purificador de Agua T1",
    "Resources_Increased_Wood": "Coleta Aumentada: Madeira",
    "Basic_Oxite_Dissolver": "Dissolvedor de Oxita Basico",
    "Wood_Basic": "Estruturas de Madeira Basica",
    "Wood_Advanced": "Estruturas de Madeira Avancada",
    "Resources_Increased_Stone": "Coleta Aumentada: Pedra",
    "Solo_Stamina": "Aumento de Energia",
    "Wood_Bow": "Arco de Madeira",
    "Stone_Arrow": "Flecha de Pedra",
    "Wood_Crate_Small": "Caixa de Madeira Pequena",
    "Wood_Rag_Torch": "Tocha de Trapos",
    "Exploration_Base_Health": "Aumento de Vida Base",
    "Solo_Health": "Aumento de Vida",
    "Building_RepairTool": "Ferramenta de Reparo",
    "Wood_Crate_Medium": "Caixa de Madeira Media",
    "Bone_Chest_Armor": "Armadura de Peito de Osso",
    "Bandage_Basic": "Bandagem Basica",
    "Exploration_Base_Movement": "Velocidade de Movimento Base",
    "Exploration_Reduced_Oxygen": "Reducao do Consumo de Oxigenio",
    "Solo_Stamina_Regen": "Regeneracao de Energia",
    "Resources_Secondary_Voxel": "Chance de Recurso Secundario",
    "Resources_Inventory_Capacity": "Capacidade do Inventario",
    "Resources_Stone_Weight": "Reducao de Peso da Pedra",
    "Exploration_Weight_Capacity": "Capacidade de Peso de Exploracao",
    "Building_Concrete_Cost": "Reducao de Custo de Concreto",
    "Building_Concrete_Weight": "Reducao de Peso do Concreto",
    "Solo_Felling_Rewards": "Recompensas ao Cortar Arvores",
    "Solo_Mining_Rewards": "Recompensas de Mineracao",
    "Solo_Crafting_Basics": "Velocidade de Criacao Basica",
    "Crafting_Bench": "Bancada de Criacao",
    "Stone_Furnace": "Fornalha de Pedra",
    "Mortar_And_Pestle": "Almofariz e Pilao",
    "Epoxy": "Resina Epoxi",
    "Carbon_Paste": "Pasta de Carbono",
    "Steel_Bloom": "Flor de Aco",
    "Armor_Bench": "Bancada de Armaduras",
    "Animal_Bench": "Bancada de Animais",
    "animal_bed": "Cama para Animais",
    "LightningRod_Basic": "Para-raios Basico",
    "Cooking_Station": "Estacao de Culinaria",
    "Salting_Station": "Estacao de Salga",
    "Exotic_Delivery_Interface": "Interface de Entrega de Exoticos",
    "Mission_Communicator_T2": "Comunicador de Missao T2",
    "Exploration_Reduced_Hunger": "Reducao da Fome",
    "Exploration_Reduced_Thirst": "Reducao da Sede",
    "Solo_Movement": "Velocidade de Movimento",
    "Firepit": "Fosso de Fogo",
    "Antibiotic_Paste": "Pasta Antibiotica",
    "Wood_Trim": "Acabamento de Madeira",
    "Waterskin": "Cantil de Agua",
    "Oxygen_Bladder": "Bolsa de Oxigenio",
    "Rain_Reservoir": "Reservatorio de Chuva",
}

RANK_MAXIMO = 9999999


def carregar_dados_perfil(caminho_perfil=None):
    """Le o Characters.json e retorna os dados brutos."""
    perfil = selecionar_perfil(caminho_perfil)
    if not perfil:
        return None

    caminho_arquivo = perfil / "Characters.json"

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def organizar_categorias(lista_talentos):
    """Traduz e agrupa talentos por categoria."""
    categorias = {}

    for talento in lista_talentos:
        nome_tecnico = talento.get("RowName", "")
        rank = talento.get("Rank", 0)
        categoria_ing = nome_tecnico.split("_")[0] if "_" in nome_tecnico else "Geral"
        categoria_pt = DICIONARIO_CATEGORIAS.get(categoria_ing, categoria_ing.upper())
        nome_traduzido = DICIONARIO_TALENTOS.get(nome_tecnico, nome_tecnico.replace("_", " "))

        categorias.setdefault(categoria_pt, []).append(
            {
                "nome": nome_traduzido,
                "rank": rank,
                "codigo": nome_tecnico,
            }
        )

    return categorias


def todos_talentos_conhecidos():
    """Retorna todos os talentos conhecidos pela ferramenta."""
    return sorted(DICIONARIO_TALENTOS.keys())


def limitar_rank(valor):
    try:
        numero = int(valor)
    except (TypeError, ValueError):
        numero = 0

    return max(0, min(numero, RANK_MAXIMO))


def obter_lista_talentos(personagem, incluir_desativados=False):
    """Retorna talentos ativos e, opcionalmente, os desativados conhecidos."""
    if not personagem:
        return []

    ativos = personagem.get("Talents", personagem.get("talentos", []))
    por_codigo = {talento.get("RowName", ""): talento for talento in ativos}
    linhas = []

    for talento in ativos:
        codigo = talento.get("RowName", "")
        categoria_ing = codigo.split("_")[0] if "_" in codigo else "Geral"
        linhas.append(
            {
                "categoria": DICIONARIO_CATEGORIAS.get(categoria_ing, categoria_ing.upper()),
                "nome": DICIONARIO_TALENTOS.get(codigo, codigo.replace("_", " ")),
                "rank": talento.get("Rank", 0),
                "codigo": codigo,
                "ativo": True,
            }
        )

    if incluir_desativados:
        for codigo in todos_talentos_conhecidos():
            if codigo in por_codigo:
                continue

            categoria_ing = codigo.split("_")[0] if "_" in codigo else "Geral"
            linhas.append(
                {
                    "categoria": DICIONARIO_CATEGORIAS.get(categoria_ing, categoria_ing.upper()),
                    "nome": DICIONARIO_TALENTOS.get(codigo, codigo.replace("_", " ")),
                    "rank": 0,
                    "codigo": codigo,
                    "ativo": False,
                }
            )

    return sorted(linhas, key=lambda item: (item["categoria"], not item["ativo"], item["nome"]))


def obter_talentos_por_categoria(personagem, incluir_desativados=False):
    """Retorna talentos agrupados para uma ficha vinda da GUI ou do JSON bruto."""
    linhas = obter_lista_talentos(personagem, incluir_desativados)
    categorias = {}

    for linha in linhas:
        categorias.setdefault(linha["categoria"], []).append(linha)

    return categorias


def definir_rank(personagem, codigo, rank):
    """Altera o rank de um talento; se ele estiver desativado, desbloqueia."""
    if not personagem or not codigo:
        return False

    rank = limitar_rank(rank)
    lista = personagem.setdefault("Talents", personagem.get("talentos", []))

    for talento in lista:
        if talento.get("RowName") == codigo:
            talento["Rank"] = rank
            return True

    lista.append({"RowName": codigo, "Rank": rank})
    return True


def desbloquear_todos(personagem, rank_padrao=1):
    """Adiciona todos os talentos conhecidos que ainda nao existem."""
    if not personagem:
        return 0

    lista = personagem.setdefault("Talents", personagem.get("talentos", []))
    existentes = {talento.get("RowName") for talento in lista}
    rank_padrao = max(1, limitar_rank(rank_padrao))
    adicionados = 0

    for codigo in todos_talentos_conhecidos():
        if codigo in existentes:
            continue

        lista.append({"RowName": codigo, "Rank": rank_padrao})
        adicionados += 1

    return adicionados


def selecionar_personagem(dados_do_jogo):
    """Mantem uma selecao simples por terminal para uso manual."""
    lista_personagens_texto = dados_do_jogo.get("Characters.json", [])
    personagens = [json.loads(texto) for texto in lista_personagens_texto]

    for i, personagem in enumerate(personagens):
        nome = personagem.get("CharacterName", "Desconhecido")
        qtd_talentos = len(personagem.get("Talents", []))
        print(f"[{i + 1}] - {nome} ({qtd_talentos} talentos aprendidos)")

    escolha = int(input("Digite o numero do personagem: ")) - 1
    if 0 <= escolha < len(personagens):
        return personagens[escolha]

    print("Escolha invalida.")
    return None


def listar_talentos():
    """Fluxo antigo por terminal."""
    dados_brutos = carregar_dados_perfil()
    if not dados_brutos:
        return

    personagem = selecionar_personagem(dados_brutos)
    if not personagem:
        return

    nome_char = personagem.get("CharacterName", "Desconhecido")
    talentos_brutos = personagem.get("Talents", [])
    talentos_agrupados = organizar_categorias(talentos_brutos)

    print(f"TALENTOS DE: {nome_char} (Total Ativos: {len(talentos_brutos)})")
    for categoria, lista_itens in talentos_agrupados.items():
        print(f"\n{categoria} ({len(lista_itens)} talentos)")
        for item in lista_itens:
            print(f"   - {item['nome']} | Rank: {item['rank']}")


if __name__ == "__main__":
    listar_talentos()
